/**
 * Chat Composable
 * Manages WebSocket connection and chat state
 */
import { ref, onMounted, onUnmounted } from 'vue'

export function useChat() {
    const messages = ref([])
    const isConnected = ref(false)
    const isProcessing = ref(false)
    const error = ref(null)

    let ws = null
    let reconnectTimeout = null
    const reconnectDelay = 3000

    /**
     * Generate unique message ID
     */
    const generateMessageId = () => {
        return `msg-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`
    }

    /**
     * Add a message to the chat
     */
    const addMessage = (type, content, data = null) => {
        messages.value.push({
            id: generateMessageId(),
            type,
            content,
            timestamp: new Date(),
            data
        })
    }

    /**
     * Connect to WebSocket
     */
    const connect = () => {
        try {
            const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
            const wsUrl = `${protocol}//${window.location.host}/api/ws/chat`

            ws = new WebSocket(wsUrl)

            ws.onopen = () => {
                console.log('WebSocket connected')
                isConnected.value = true
                error.value = null
            }

            ws.onmessage = (event) => {
                try {
                    const message = JSON.parse(event.data)
                    handleMessage(message)
                } catch (err) {
                    console.error('Failed to parse WebSocket message:', err)
                }
            }

            ws.onerror = (event) => {
                console.error('WebSocket error:', event)
                error.value = 'Connection error occurred'
            }

            ws.onclose = () => {
                console.log('WebSocket disconnected')
                isConnected.value = false

                // Attempt to reconnect
                if (!reconnectTimeout) {
                    reconnectTimeout = window.setTimeout(() => {
                        reconnectTimeout = null
                        connect()
                    }, reconnectDelay)
                }
            }
        } catch (err) {
            console.error('Failed to create WebSocket:', err)
            error.value = 'Failed to connect to server'
        }
    }

    /**
     * Handle incoming WebSocket messages
     */
    const handleMessage = (message) => {
        switch (message.type) {
            case 'system':
                addMessage('system', message.message || 'System message')
                break

            case 'processing':
                isProcessing.value = true
                break

            case 'response':
                isProcessing.value = false
                if (message.success && message.data) {
                    const result = message.data.result
                    const narrative = result?.narrative || 'Analysis complete'
                    addMessage('assistant', narrative, result)
                } else {
                    addMessage('error', message.data?.message || 'Failed to process query')
                }
                break

            case 'error':
                isProcessing.value = false
                addMessage('error', message.message || 'An error occurred')
                break

            case 'pong':
                // Handle ping/pong for keep-alive
                break
        }
    }

    /**
     * Send a query through WebSocket
     */
    const sendQuery = (query) => {
        if (!ws || ws.readyState !== WebSocket.OPEN) {
            error.value = 'Not connected to server'
            return
        }

        // Add user message to chat
        addMessage('user', query)

        // Send query to server
        const message = {
            type: 'query',
            query
        }

        ws.send(JSON.stringify(message))
    }

    /**
     * Disconnect WebSocket
     */
    const disconnect = () => {
        if (reconnectTimeout) {
            clearTimeout(reconnectTimeout)
            reconnectTimeout = null
        }

        if (ws) {
            ws.close()
            ws = null
        }

        isConnected.value = false
    }

    /**
     * Clear all messages
     */
    const clearMessages = () => {
        messages.value = []
    }

    // Lifecycle hooks
    onMounted(() => {
        connect()
    })

    onUnmounted(() => {
        disconnect()
    })

    return {
        messages,
        isConnected,
        isProcessing,
        error,
        sendQuery,
        clearMessages,
        connect,
        disconnect
    }
}
