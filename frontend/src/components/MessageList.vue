<template>
    <div class="message-list" ref="messageListRef">
        <div class="messages-container">
            <div v-for="message in messages" :key="message.id" class="message-wrapper" :class="message.type">
                <div class="message-bubble" :class="message.type">
                    <div class="message-header" v-if="message.type !== 'user'">
                        <div class="avatar">
                            <svg v-if="message.type === 'assistant'" xmlns="http://www.w3.org/2000/svg"
                                viewBox="0 0 24 24" fill="currentColor">
                                <path
                                    d="M11.25 4.533A9.707 9.707 0 006 3a9.735 9.735 0 00-3.25.555.75.75 0 00-.5.707v14.25a.75.75 0 001 .707A8.237 8.237 0 016 18.75c1.995 0 3.823.707 5.25 1.886V4.533zM12.75 20.636A8.214 8.214 0 0118 18.75c.966 0 1.89.166 2.75.47a.75.75 0 001-.708V4.262a.75.75 0 00-.5-.707A9.735 9.735 0 0018 3a9.707 9.707 0 00-5.25 1.533v16.103z" />
                            </svg>
                            <svg v-else-if="message.type === 'system'" xmlns="http://www.w3.org/2000/svg"
                                viewBox="0 0 24 24" fill="currentColor">
                                <path fill-rule="evenodd"
                                    d="M2.25 12c0-5.385 4.365-9.75 9.75-9.75s9.75 4.365 9.75 9.75-4.365 9.75-9.75 9.75S2.25 17.385 2.25 12zm8.706-1.442c1.146-.573 2.437.463 2.126 1.706l-.709 2.836.042-.02a.75.75 0 01.67 1.34l-.04.022c-1.147.573-2.438-.463-2.127-1.706l.71-2.836-.042.02a.75.75 0 11-.671-1.34l.041-.022zM12 9a.75.75 0 100-1.5.75.75 0 000 1.5z"
                                    clip-rule="evenodd" />
                            </svg>
                            <svg v-else xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
                                <path fill-rule="evenodd"
                                    d="M9.401 3.003c1.155-2 4.043-2 5.197 0l7.355 12.748c1.154 2-.29 4.5-2.599 4.5H4.645c-2.309 0-3.752-2.5-2.598-4.5L9.4 3.003zM12 8.25a.75.75 0 01.75.75v3.75a.75.75 0 01-1.5 0V9a.75.75 0 01.75-.75zm0 8.25a.75.75 0 100-1.5.75.75 0 000 1.5z"
                                    clip-rule="evenodd" />
                            </svg>
                        </div>
                        <span class="message-label">{{ getMessageLabel(message.type) }}</span>
                    </div>

                    <div class="message-content">
                        {{ message.content }}
                    </div>

                    <div class="message-time">
                        {{ formatTime(message.timestamp) }}
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script>
import { ref, watch, nextTick } from 'vue'

export default {
    name: 'MessageList',
    props: {
        messages: {
            type: Array,
            required: true
        }
    },
    setup(props) {
        const messageListRef = ref(null)

        const getMessageLabel = (type) => {
            switch (type) {
                case 'assistant':
                    return 'AI Assistant'
                case 'system':
                    return 'System'
                case 'error':
                    return 'Error'
                default:
                    return ''
            }
        }

        const formatTime = (date) => {
            return new Date(date).toLocaleTimeString('en-US', {
                hour: '2-digit',
                minute: '2-digit'
            })
        }

        const scrollToBottom = async () => {
            await nextTick()
            if (messageListRef.value) {
                messageListRef.value.scrollTop = messageListRef.value.scrollHeight
            }
        }

        // Auto-scroll when new messages arrive
        watch(() => props.messages.length, () => {
            scrollToBottom()
        })

        return {
            messageListRef,
            getMessageLabel,
            formatTime
        }
    }
}
</script>

<style scoped>
.message-list {
    flex: 1;
    overflow-y: auto;
    padding: 2rem 1.5rem;
    scroll-behavior: smooth;
}

.messages-container {
    max-width: 900px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
}

.message-wrapper {
    display: flex;
    animation: slideIn 0.3s ease-out;
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.message-wrapper.user {
    justify-content: flex-end;
}

.message-bubble {
    max-width: 75%;
    padding: 1rem 1.25rem;
    border-radius: 1.25rem;
    position: relative;
}

.message-bubble.user {
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    color: white;
    border-bottom-right-radius: 0.25rem;
    box-shadow: 0 4px 6px -1px rgba(99, 102, 241, 0.3);
}

.message-bubble.assistant {
    background: white;
    color: #1f2937;
    border-bottom-left-radius: 0.25rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    border: 1px solid rgba(0, 0, 0, 0.05);
}

.message-bubble.system {
    background: linear-gradient(135deg, #3b82f6 0%, #06b6d4 100%);
    color: white;
    border-radius: 0.75rem;
    box-shadow: 0 4px 6px -1px rgba(59, 130, 246, 0.3);
}

.message-bubble.error {
    background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
    color: white;
    border-radius: 0.75rem;
    box-shadow: 0 4px 6px -1px rgba(239, 68, 68, 0.3);
}

.message-header {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.5rem;
}

.avatar {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: rgba(0, 0, 0, 0.1);
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 4px;
}

.avatar svg {
    width: 100%;
    height: 100%;
}

.message-label {
    font-size: 0.75rem;
    font-weight: 600;
    opacity: 0.9;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.message-content {
    font-size: 1rem;
    line-height: 1.6;
    white-space: pre-wrap;
    word-wrap: break-word;
}

.message-time {
    font-size: 0.75rem;
    opacity: 0.6;
    margin-top: 0.5rem;
    text-align: right;
}

/* Scrollbar styling */
.message-list::-webkit-scrollbar {
    width: 8px;
}

.message-list::-webkit-scrollbar-track {
    background: rgba(0, 0, 0, 0.05);
    border-radius: 4px;
}

.message-list::-webkit-scrollbar-thumb {
    background: rgba(99, 102, 241, 0.3);
    border-radius: 4px;
}

.message-list::-webkit-scrollbar-thumb:hover {
    background: rgba(99, 102, 241, 0.5);
}
</style>
