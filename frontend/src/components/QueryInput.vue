<template>
    <div class="query-input-container">
        <form @submit.prevent="handleSubmit" class="query-form">
            <div class="input-wrapper">
                <textarea v-model="inputValue" @keydown.enter.exact.prevent="handleSubmit"
                    placeholder="Ask about your team's tasks... (e.g., 'What tasks were completed this week on ProjectX?')"
                    class="query-textarea" rows="1" :disabled="disabled" ref="textareaRef"></textarea>
                <button type="submit" class="send-button" :disabled="disabled || !inputValue.trim()"
                    :class="{ 'active': inputValue.trim() }">
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" class="send-icon">
                        <path
                            d="M3.478 2.405a.75.75 0 00-.926.94l2.432 7.905H13.5a.75.75 0 010 1.5H4.984l-2.432 7.905a.75.75 0 00.926.94 60.519 60.519 0 0018.445-8.986.75.75 0 000-1.218A60.517 60.517 0 003.478 2.405z" />
                    </svg>
                </button>
            </div>
            <div class="suggestions">
                <button v-for="suggestion in suggestions" :key="suggestion" type="button"
                    @click="applySuggestion(suggestion)" class="suggestion-chip" :disabled="disabled">
                    {{ suggestion }}
                </button>
            </div>
        </form>
    </div>
</template>

<script>
import { ref, watch, nextTick } from 'vue'

export default {
    name: 'QueryInput',
    props: {
        disabled: {
            type: Boolean,
            default: false
        }
    },
    emits: ['submit'],
    setup(props, { emit }) {
        const inputValue = ref('')
        const textareaRef = ref(null)

        const suggestions = [
            'Weekly tasks on ProjectX',
            'Evaluate team_member1 and team_member2',
            'Critical bugs this week'
        ]

        const handleSubmit = () => {
            const query = inputValue.value.trim()
            if (query && !props.disabled) {
                emit('submit', query)
                inputValue.value = ''
                resetTextareaHeight()
            }
        }

        const applySuggestion = (suggestion) => {
            inputValue.value = suggestion
            focusTextarea()
        }

        const focusTextarea = async () => {
            await nextTick()
            textareaRef.value?.focus()
        }

        const resetTextareaHeight = () => {
            if (textareaRef.value) {
                textareaRef.value.style.height = 'auto'
            }
        }

        // Auto-resize textarea
        watch(inputValue, async () => {
            await nextTick()
            if (textareaRef.value) {
                textareaRef.value.style.height = 'auto'
                textareaRef.value.style.height = textareaRef.value.scrollHeight + 'px'
            }
        })

        return {
            inputValue,
            textareaRef,
            suggestions,
            handleSubmit,
            applySuggestion
        }
    }
}
</script>

<style scoped>
.query-input-container {
    padding: 1.5rem;
    background: linear-gradient(to bottom, transparent, rgba(255, 255, 255, 0.5));
    backdrop-filter: blur(10px);
    border-top: 1px solid rgba(0, 0, 0, 0.05);
}

.query-form {
    max-width: 900px;
    margin: 0 auto;
}

.input-wrapper {
    position: relative;
    display: flex;
    align-items: flex-end;
    gap: 0.75rem;
    background: white;
    border-radius: 1.5rem;
    padding: 0.75rem 1rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    transition: all 0.3s ease;
}

.input-wrapper:focus-within {
    box-shadow: 0 10px 15px -3px rgba(99, 102, 241, 0.2), 0 4px 6px -2px rgba(99, 102, 241, 0.1);
    border: 2px solid rgba(99, 102, 241, 0.3);
    padding: calc(0.75rem - 2px) calc(1rem - 2px);
}

.query-textarea {
    flex: 1;
    border: none;
    outline: none;
    resize: none;
    font-size: 1rem;
    font-family: 'Inter', sans-serif;
    line-height: 1.5;
    max-height: 200px;
    overflow-y: auto;
    background: transparent;
}

.query-textarea::placeholder {
    color: #9ca3af;
}

.query-textarea:disabled {
    opacity: 0.5;
    cursor: not-allowed;
}

.send-button {
    flex-shrink: 0;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    border: none;
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    color: white;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.3s ease;
    opacity: 0.5;
    transform: scale(0.9);
}

.send-button.active {
    opacity: 1;
    transform: scale(1);
}

.send-button:hover:not(:disabled) {
    transform: scale(1.05);
    box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);
}

.send-button:active:not(:disabled) {
    transform: scale(0.95);
}

.send-button:disabled {
    cursor: not-allowed;
    opacity: 0.3;
}

.send-icon {
    width: 20px;
    height: 20px;
}

.suggestions {
    display: flex;
    gap: 0.5rem;
    margin-top: 0.75rem;
    flex-wrap: wrap;
}

.suggestion-chip {
    padding: 0.5rem 1rem;
    border-radius: 1rem;
    border: 1px solid rgba(99, 102, 241, 0.2);
    background: rgba(99, 102, 241, 0.05);
    color: #6366f1;
    font-size: 0.875rem;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s ease;
    white-space: nowrap;
}

.suggestion-chip:hover:not(:disabled) {
    background: rgba(99, 102, 241, 0.1);
    border-color: rgba(99, 102, 241, 0.4);
    transform: translateY(-2px);
}

.suggestion-chip:active:not(:disabled) {
    transform: translateY(0);
}

.suggestion-chip:disabled {
    opacity: 0.5;
    cursor: not-allowed;
}
</style>
