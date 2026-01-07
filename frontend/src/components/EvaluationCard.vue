<template>
    <div class="evaluation-card" :class="{ 'top-performer': isTopPerformer }">
        <div class="card-header">
            <div class="member-info">
                <div class="avatar-circle">
                    {{ getInitials(evaluation.member_name) }}
                </div>
                <div>
                    <h3 class="member-name">{{ evaluation.member_name }}</h3>
                    <span v-if="isTopPerformer" class="top-badge">
                        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"
                            class="badge-icon">
                            <path fill-rule="evenodd"
                                d="M10.788 3.21c.448-1.077 1.976-1.077 2.424 0l2.082 5.007 5.404.433c1.164.093 1.636 1.545.749 2.305l-4.117 3.527 1.257 5.273c.271 1.136-.964 2.033-1.96 1.425L12 18.354 7.373 21.18c-.996.608-2.231-.29-1.96-1.425l1.257-5.273-4.117-3.527c-.887-.76-.415-2.212.749-2.305l5.404-.433 2.082-5.006z"
                                clip-rule="evenodd" />
                        </svg>
                        Top Performer
                    </span>
                </div>
            </div>
            <div class="consistency-score">
                <div class="score-circle" :style="{ '--score': evaluation.consistency_score }">
                    <span class="score-value">{{ evaluation.consistency_score }}</span>
                </div>
                <span class="score-label">Consistency</span>
            </div>
        </div>

        <div class="metrics-grid">
            <div class="metric">
                <div class="metric-icon blue">
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
                        <path fill-rule="evenodd"
                            d="M2.25 12c0-5.385 4.365-9.75 9.75-9.75s9.75 4.365 9.75 9.75-4.365 9.75-9.75 9.75S2.25 17.385 2.25 12zm13.36-1.814a.75.75 0 10-1.22-.872l-3.236 4.53L9.53 12.22a.75.75 0 00-1.06 1.06l2.25 2.25a.75.75 0 001.14-.094l3.75-5.25z"
                            clip-rule="evenodd" />
                    </svg>
                </div>
                <div class="metric-content">
                    <div class="metric-value">{{ evaluation.completed_tasks }}/{{ evaluation.total_tasks }}</div>
                    <div class="metric-label">Tasks Completed</div>
                </div>
            </div>

            <div class="metric">
                <div class="metric-icon red">
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
                        <path fill-rule="evenodd"
                            d="M12 2.25c-5.385 0-9.75 4.365-9.75 9.75s4.365 9.75 9.75 9.75 9.75-4.365 9.75-9.75S17.385 2.25 12 2.25zm-1.72 6.97a.75.75 0 10-1.06 1.06L10.94 12l-1.72 1.72a.75.75 0 101.06 1.06L12 13.06l1.72 1.72a.75.75 0 101.06-1.06L13.06 12l1.72-1.72a.75.75 0 10-1.06-1.06L12 10.94l-1.72-1.72z"
                            clip-rule="evenodd" />
                    </svg>
                </div>
                <div class="metric-content">
                    <div class="metric-value">{{ evaluation.bugs_fixed }}</div>
                    <div class="metric-label">Bugs Fixed</div>
                </div>
            </div>

            <div class="metric">
                <div class="metric-icon purple">
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
                        <path fill-rule="evenodd"
                            d="M9 4.5a.75.75 0 01.721.544l.813 2.846a3.75 3.75 0 002.576 2.576l2.846.813a.75.75 0 010 1.442l-2.846.813a3.75 3.75 0 00-2.576 2.576l-.813 2.846a.75.75 0 01-1.442 0l-.813-2.846a3.75 3.75 0 00-2.576-2.576l-2.846-.813a.75.75 0 010-1.442l2.846-.813A3.75 3.75 0 007.466 7.89l.813-2.846A.75.75 0 019 4.5zM18 1.5a.75.75 0 01.728.568l.258 1.036c.236.94.97 1.674 1.91 1.91l1.036.258a.75.75 0 010 1.456l-1.036.258c-.94.236-1.674.97-1.91 1.91l-.258 1.036a.75.75 0 01-1.456 0l-.258-1.036a2.625 2.625 0 00-1.91-1.91l-1.036-.258a.75.75 0 010-1.456l1.036-.258a2.625 2.625 0 001.91-1.91l.258-1.036A.75.75 0 0118 1.5zM16.5 15a.75.75 0 01.712.513l.394 1.183c.15.447.5.799.948.948l1.183.395a.75.75 0 010 1.422l-1.183.395c-.447.15-.799.5-.948.948l-.395 1.183a.75.75 0 01-1.422 0l-.395-1.183a1.5 1.5 0 00-.948-.948l-1.183-.395a.75.75 0 010-1.422l1.183-.395c.447-.15.799-.5.948-.948l.395-1.183A.75.75 0 0116.5 15z"
                            clip-rule="evenodd" />
                    </svg>
                </div>
                <div class="metric-content">
                    <div class="metric-value">{{ evaluation.features_delivered }}</div>
                    <div class="metric-label">Features Delivered</div>
                </div>
            </div>

            <div class="metric">
                <div class="metric-icon orange">
                    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
                        <path fill-rule="evenodd"
                            d="M12 2.25c-5.385 0-9.75 4.365-9.75 9.75s4.365 9.75 9.75 9.75 9.75-4.365 9.75-9.75S17.385 2.25 12 2.25zM12.75 6a.75.75 0 00-1.5 0v6c0 .414.336.75.75.75h4.5a.75.75 0 000-1.5h-3.75V6z"
                            clip-rule="evenodd" />
                    </svg>
                </div>
                <div class="metric-content">
                    <div class="metric-value">{{ evaluation.average_completion_time_days.toFixed(1) }}d</div>
                    <div class="metric-label">Avg Completion Time</div>
                </div>
            </div>
        </div>

        <div class="progress-bar-container">
            <div class="progress-label">
                <span>Completion Rate</span>
                <span class="progress-percentage">{{ evaluation.completion_rate }}%</span>
            </div>
            <div class="progress-bar">
                <div class="progress-fill" :style="{ width: `${evaluation.completion_rate}%` }"></div>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    name: 'EvaluationCard',
    props: {
        evaluation: {
            type: Object,
            required: true
        },
        isTopPerformer: {
            type: Boolean,
            default: false
        }
    },
    setup() {
        const getInitials = (name) => {
            return name
                .split('_')
                .map(part => part[0])
                .join('')
                .toUpperCase()
                .slice(0, 2)
        }

        return {
            getInitials
        }
    }
}
</script>

<style scoped>
.evaluation-card {
    background: white;
    border-radius: 1.5rem;
    padding: 2rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
    border: 2px solid transparent;
}

.evaluation-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
}

.evaluation-card.top-performer {
    border-color: #f59e0b;
    background: linear-gradient(to bottom right, #fffbeb, white);
}

.card-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 2rem;
    padding-bottom: 1.5rem;
    border-bottom: 2px solid rgba(0, 0, 0, 0.05);
}

.member-info {
    display: flex;
    align-items: center;
    gap: 1rem;
}

.avatar-circle {
    width: 56px;
    height: 56px;
    border-radius: 50%;
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.25rem;
    font-weight: 700;
    box-shadow: 0 4px 6px rgba(99, 102, 241, 0.3);
}

.member-name {
    margin: 0 0 0.25rem 0;
    font-size: 1.25rem;
    font-weight: 600;
    color: #1f2937;
}

.top-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.25rem;
    padding: 0.25rem 0.75rem;
    background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
    color: white;
    border-radius: 1rem;
    font-size: 0.75rem;
    font-weight: 600;
}

.badge-icon {
    width: 14px;
    height: 14px;
}

.consistency-score {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.5rem;
}

.score-circle {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    background: conic-gradient(#10b981 0%,
            #10b981 calc(var(--score) * 1%),
            rgba(16, 185, 129, 0.1) calc(var(--score) * 1%),
            rgba(16, 185, 129, 0.1) 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
}

.score-circle::before {
    content: '';
    position: absolute;
    width: 52px;
    height: 52px;
    border-radius: 50%;
    background: white;
}

.score-value {
    position: relative;
    z-index: 1;
    font-size: 1.125rem;
    font-weight: 700;
    color: #1f2937;
}

.score-label {
    font-size: 0.75rem;
    color: #6b7280;
    font-weight: 500;
}

.metrics-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1rem;
    margin-bottom: 1.5rem;
}

.metric {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 1rem;
    background: rgba(0, 0, 0, 0.02);
    border-radius: 0.75rem;
    transition: all 0.2s ease;
}

.metric:hover {
    background: rgba(0, 0, 0, 0.04);
    transform: scale(1.02);
}

.metric-icon {
    width: 40px;
    height: 40px;
    border-radius: 0.75rem;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.metric-icon svg {
    width: 20px;
    height: 20px;
    color: white;
}

.metric-icon.blue {
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
}

.metric-icon.red {
    background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
}

.metric-icon.purple {
    background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%);
}

.metric-icon.orange {
    background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
}

.metric-content {
    flex: 1;
}

.metric-value {
    font-size: 1.125rem;
    font-weight: 700;
    color: #1f2937;
    margin-bottom: 0.125rem;
}

.metric-label {
    font-size: 0.75rem;
    color: #6b7280;
    font-weight: 500;
}

.progress-bar-container {
    margin-top: 1.5rem;
}

.progress-label {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
    font-size: 0.875rem;
    font-weight: 500;
    color: #6b7280;
}

.progress-percentage {
    color: #6366f1;
    font-weight: 700;
}

.progress-bar {
    height: 8px;
    background: rgba(99, 102, 241, 0.1);
    border-radius: 1rem;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #6366f1 0%, #8b5cf6 100%);
    border-radius: 1rem;
    transition: width 1s ease-out;
}

@media (max-width: 640px) {
    .metrics-grid {
        grid-template-columns: 1fr;
    }
}
</style>
