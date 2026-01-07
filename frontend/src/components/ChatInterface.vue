<template>
    <div class="chat-interface">
        <!-- Header -->
        <div class="chat-header">
            <div class="header-content">
                <div class="logo-section">
                    <div class="logo-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
                            <path
                                d="M11.25 4.533A9.707 9.707 0 006 3a9.735 9.735 0 00-3.25.555.75.75 0 00-.5.707v14.25a.75.75 0 001 .707A8.237 8.237 0 016 18.75c1.995 0 3.823.707 5.25 1.886V4.533zM12.75 20.636A8.214 8.214 0 0118 18.75c.966 0 1.89.166 2.75.47a.75.75 0 001-.708V4.262a.75.75 0 00-.5-.707A9.735 9.735 0 0018 3a9.707 9.707 0 00-5.25 1.533v16.103z" />
                        </svg>
                    </div>
                    <div>
                        <h1 class="app-title">MCP Task Analytics</h1>
                        <p class="app-subtitle">AI-Powered Team Insights</p>
                    </div>
                </div>

                <div class="header-actions">
                    <div class="connection-status" :class="{ connected: isConnected }">
                        <div class="status-dot"></div>
                        <span>{{ isConnected ? 'Connected' : 'Disconnected' }}</span>
                    </div>
                    <button @click="handleClearChat" class="icon-button" title="Clear chat">
                        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
                            <path fill-rule="evenodd"
                                d="M16.5 4.478v.227a48.816 48.816 0 013.878.512.75.75 0 11-.256 1.478l-.209-.035-1.005 13.07a3 3 0 01-2.991 2.77H8.084a3 3 0 01-2.991-2.77L4.087 6.66l-.209.035a.75.75 0 01-.256-1.478A48.567 48.567 0 017.5 4.705v-.227c0-1.564 1.213-2.9 2.816-2.951a52.662 52.662 0 013.369 0c1.603.051 2.815 1.387 2.815 2.951zm-6.136-1.452a51.196 51.196 0 013.273 0C14.39 3.05 15 3.684 15 4.478v.113a49.488 49.488 0 00-6 0v-.113c0-.794.609-1.428 1.364-1.452zm-.355 5.945a.75.75 0 10-1.5.058l.347 9a.75.75 0 101.499-.058l-.346-9zm5.48.058a.75.75 0 10-1.498-.058l-.347 9a.75.75 0 001.5.058l.345-9z"
                                clip-rule="evenodd" />
                        </svg>
                    </button>
                </div>
            </div>
        </div>

        <!-- Messages Area -->
        <div class="chat-body">
            <MessageList :messages="messages" />

            <!-- Loading Indicator -->
            <div v-if="isProcessing" class="processing-container">
                <LoadingIndicator message="Analyzing your query..." />
            </div>

            <!-- Analytics/Evaluation Display -->
            <div v-if="currentResult" class="result-container">
                <AnalyticsDisplay v-if="currentResult.type === 'weekly_analytics'" :data="currentResult" />

                <div v-else-if="currentResult.type === 'member_evaluation' && currentResult.evaluation"
                    class="evaluation-container">
                    <h2 class="section-title">Team Member Evaluation</h2>
                    <div class="evaluation-grid">
                        <EvaluationCard v-for="evaluation in currentResult.evaluation.evaluations"
                            :key="evaluation.member_name" :evaluation="evaluation"
                            :is-top-performer="evaluation.member_name === currentResult.evaluation.top_performer" />
                    </div>
                    <AnalyticsDisplay :data="currentResult" />
                </div>
            </div>

            <!-- Error Display -->
            <div v-if="error" class="error-banner">
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" class="error-icon">
                    <path fill-rule="evenodd"
                        d="M9.401 3.003c1.155-2 4.043-2 5.197 0l7.355 12.748c1.154 2-.29 4.5-2.599 4.5H4.645c-2.309 0-3.752-2.5-2.598-4.5L9.4 3.003zM12 8.25a.75.75 0 01.75.75v3.75a.75.75 0 01-1.5 0V9a.75.75 0 01.75-.75zm0 8.25a.75.75 0 100-1.5.75.75 0 000 1.5z"
                        clip-rule="evenodd" />
                </svg>
                <span>{{ error }}</span>
            </div>
        </div>

        <!-- Input Area -->
        <QueryInput :disabled="!isConnected || isProcessing" @submit="handleQuerySubmit" />
    </div>
</template>

<script>
import { ref, watch } from 'vue'
import { useChat } from '@/composables/useChat.js'
import MessageList from './MessageList.vue'
import QueryInput from './QueryInput.vue'
import LoadingIndicator from './LoadingIndicator.vue'
import AnalyticsDisplay from './AnalyticsDisplay.vue'
import EvaluationCard from './EvaluationCard.vue'

export default {
    name: 'ChatInterface',
    components: {
        MessageList,
        QueryInput,
        LoadingIndicator,
        AnalyticsDisplay,
        EvaluationCard
    },
    setup() {
        const { messages, isConnected, isProcessing, error, sendQuery, clearMessages } = useChat()

        const currentResult = ref(null)

        const handleQuerySubmit = (query) => {
            currentResult.value = null
            sendQuery(query)
        }

        const handleClearChat = () => {
            if (confirm('Are you sure you want to clear the chat history?')) {
                clearMessages()
                currentResult.value = null
            }
        }

        // Watch for new assistant messages with data
        watch(messages, (newMessages) => {
            const lastMessage = newMessages[newMessages.length - 1]
            if (lastMessage?.type === 'assistant' && lastMessage.data) {
                currentResult.value = lastMessage.data
            }
        }, { deep: true })

        return {
            messages,
            isConnected,
            isProcessing,
            error,
            currentResult,
            handleQuerySubmit,
            handleClearChat
        }
    }
}
</script>

<style scoped>
.chat-interface {
    display: flex;
    flex-direction: column;
    height: 100vh;
    background: linear-gradient(to bottom right, #f9fafb, #f3f4f6);
}

.chat-header {
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    color: white;
    padding: 1.5rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    position: relative;
    overflow: hidden;
}

.chat-header::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.05'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
    opacity: 0.5;
}

.header-content {
    position: relative;
    z-index: 1;
    display: flex;
    justify-content: space-between;
    align-items: center;
    max-width: 1400px;
    margin: 0 auto;
}

.logo-section {
    display: flex;
    align-items: center;
    gap: 1rem;
}

.logo-icon {
    width: 48px;
    height: 48px;
    background: rgba(255, 255, 255, 0.2);
    backdrop-filter: blur(10px);
    border-radius: 1rem;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.logo-icon svg {
    width: 28px;
    height: 28px;
}

.app-title {
    margin: 0;
    font-size: 1.5rem;
    font-weight: 700;
    letter-spacing: -0.5px;
}

.app-subtitle {
    margin: 0;
    font-size: 0.875rem;
    opacity: 0.9;
    font-weight: 400;
}

.header-actions {
    display: flex;
    align-items: center;
    gap: 1rem;
}

.connection-status {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 1rem;
    background: rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(10px);
    border-radius: 2rem;
    font-size: 0.875rem;
    font-weight: 500;
    border: 1px solid rgba(255, 255, 255, 0.2);
}

.status-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #ef4444;
    animation: pulse 2s ease-in-out infinite;
}

.connection-status.connected .status-dot {
    background: #10b981;
}

@keyframes pulse {

    0%,
    100% {
        opacity: 1;
    }

    50% {
        opacity: 0.5;
    }
}

.icon-button {
    width: 40px;
    height: 40px;
    border-radius: 0.75rem;
    border: none;
    background: rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(10px);
    color: white;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.2s ease;
    border: 1px solid rgba(255, 255, 255, 0.2);
}

.icon-button:hover {
    background: rgba(255, 255, 255, 0.25);
    transform: scale(1.05);
}

.icon-button svg {
    width: 20px;
    height: 20px;
}

.chat-body {
    flex: 1;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
}

.processing-container {
    padding: 2rem;
    display: flex;
    justify-content: center;
}

.result-container {
    max-width: 1400px;
    margin: 0 auto;
    width: 100%;
}

.evaluation-container {
    padding: 2rem;
}

.section-title {
    font-size: 1.75rem;
    font-weight: 700;
    color: #1f2937;
    margin: 0 0 1.5rem 0;
    text-align: center;
}

.evaluation-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
    gap: 1.5rem;
    margin-bottom: 2rem;
}

.error-banner {
    margin: 1rem;
    padding: 1rem 1.5rem;
    background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
    border: 1px solid #fca5a5;
    border-radius: 0.75rem;
    display: flex;
    align-items: center;
    gap: 0.75rem;
    color: #991b1b;
    font-weight: 500;
    animation: slideIn 0.3s ease-out;
}

.error-icon {
    width: 24px;
    height: 24px;
    flex-shrink: 0;
}

@media (max-width: 768px) {
    .chat-header {
        padding: 1rem;
    }

    .header-content {
        flex-direction: column;
        gap: 1rem;
        align-items: flex-start;
    }

    .app-title {
        font-size: 1.25rem;
    }

    .evaluation-grid {
        grid-template-columns: 1fr;
    }
}
</style>
