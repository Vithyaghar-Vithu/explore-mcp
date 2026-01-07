<template>
    <div class="analytics-display" v-if="data">
        <!-- Summary Stats -->
        <div class="stats-grid" v-if="summaryStats">
            <div v-for="stat in summaryStats.stats" :key="stat.label" class="stat-card" :class="stat.color">
                <div class="stat-value">{{ stat.value }}</div>
                <div class="stat-label">{{ stat.label }}</div>
            </div>
        </div>

        <!-- Weekly Analytics Charts -->
        <div v-if="data.type === 'weekly_analytics' && weeklyChartData" class="charts-container">
            <div class="chart-card">
                <h3 class="chart-title">Task Completion Status</h3>
                <div class="chart-wrapper">
                    <Doughnut :data="weeklyChartData.taskCompletion" :options="chartOptions" />
                </div>
            </div>

            <div class="chart-card">
                <h3 class="chart-title">Task Types Distribution</h3>
                <div class="chart-wrapper">
                    <Pie :data="weeklyChartData.taskTypes" :options="chartOptions" />
                </div>
            </div>

            <div class="chart-card">
                <h3 class="chart-title">Critical Bugs Status</h3>
                <div class="chart-wrapper">
                    <Doughnut :data="weeklyChartData.criticalBugs" :options="chartOptions" />
                </div>
            </div>
        </div>

        <!-- Member Evaluation Charts -->
        <div v-if="data.type === 'member_evaluation' && evaluationChartData" class="charts-container">
            <div class="chart-card full-width">
                <h3 class="chart-title">Completion Rates Comparison</h3>
                <div class="chart-wrapper">
                    <Bar :data="evaluationChartData.completionRates" :options="barChartOptions" />
                </div>
            </div>

            <div class="chart-card full-width">
                <h3 class="chart-title">Task Breakdown by Member</h3>
                <div class="chart-wrapper">
                    <Bar :data="evaluationChartData.taskBreakdown" :options="barChartOptions" />
                </div>
            </div>

            <div class="chart-card">
                <h3 class="chart-title">Consistency Scores</h3>
                <div class="chart-wrapper">
                    <Bar :data="evaluationChartData.consistencyScores" :options="barChartOptions" />
                </div>
            </div>
        </div>

        <!-- Insights -->
        <div v-if="data.evaluation?.insights && data.evaluation.insights.length > 0" class="insights-section">
            <h3 class="insights-title">
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" class="icon">
                    <path
                        d="M12 .75a8.25 8.25 0 00-4.135 15.39c.686.398 1.115 1.008 1.134 1.623a.75.75 0 00.577.706c.352.083.71.148 1.074.195.323.041.6-.218.6-.544v-4.661a6.714 6.714 0 01-.937-.171.75.75 0 11.374-1.453 5.261 5.261 0 002.626 0 .75.75 0 11.374 1.452 6.712 6.712 0 01-.937.172v4.66c0 .327.277.586.6.545.364-.047.722-.112 1.074-.195a.75.75 0 00.577-.706c.02-.615.448-1.225 1.134-1.623A8.25 8.25 0 0012 .75z" />
                    <path fill-rule="evenodd"
                        d="M9.013 19.9a.75.75 0 01.877-.597 11.319 11.319 0 004.22 0 .75.75 0 11.28 1.473 12.819 12.819 0 01-4.78 0 .75.75 0 01-.597-.876zM9.754 22.344a.75.75 0 01.824-.668 13.682 13.682 0 002.844 0 .75.75 0 11.156 1.492 15.156 15.156 0 01-3.156 0 .75.75 0 01-.668-.824z"
                        clip-rule="evenodd" />
                </svg>
                Key Insights
            </h3>
            <div class="insights-list">
                <div v-for="(insight, index) in data.evaluation.insights" :key="index" class="insight-item">
                    <div class="insight-icon">💡</div>
                    <p class="insight-text">{{ insight }}</p>
                </div>
            </div>
        </div>
    </div>
</template>

<script>
import { computed } from 'vue'
import { Chart as ChartJS, ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement, Title } from 'chart.js'
import { Doughnut, Pie, Bar } from 'vue-chartjs'
import { useAnalytics } from '@/composables/useAnalytics.js'

ChartJS.register(ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement, Title)

export default {
    name: 'AnalyticsDisplay',
    components: {
        Doughnut,
        Pie,
        Bar
    },
    props: {
        data: {
            type: Object,
            default: null
        }
    },
    setup(props) {
        const dataRef = computed(() => props.data)
        const { weeklyChartData, evaluationChartData, summaryStats } = useAnalytics(dataRef)

        const chartOptions = {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 15,
                        font: {
                            family: 'Inter',
                            size: 12
                        }
                    }
                }
            }
        }

        const barChartOptions = {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 15,
                        font: {
                            family: 'Inter',
                            size: 12
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            }
        }

        return {
            weeklyChartData,
            evaluationChartData,
            summaryStats,
            chartOptions,
            barChartOptions
        }
    }
}
</script>

<style scoped>
.analytics-display {
    padding: 2rem;
    animation: fadeIn 0.5s ease-out;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(20px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1rem;
    margin-bottom: 2rem;
}

.stat-card {
    padding: 1.5rem;
    border-radius: 1rem;
    background: white;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    border-left: 4px solid;
    transition: all 0.3s ease;
}

.stat-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}

.stat-card.blue {
    border-left-color: #3b82f6;
}

.stat-card.green {
    border-left-color: #10b981;
}

.stat-card.red {
    border-left-color: #ef4444;
}

.stat-card.purple {
    border-left-color: #8b5cf6;
}

.stat-card.yellow {
    border-left-color: #f59e0b;
}

.stat-value {
    font-size: 2rem;
    font-weight: 700;
    color: #1f2937;
    margin-bottom: 0.5rem;
}

.stat-label {
    font-size: 0.875rem;
    color: #6b7280;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.charts-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 1.5rem;
    margin-bottom: 2rem;
}

.chart-card {
    background: white;
    border-radius: 1rem;
    padding: 1.5rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
}

.chart-card:hover {
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}

.chart-card.full-width {
    grid-column: 1 / -1;
}

.chart-title {
    font-size: 1.125rem;
    font-weight: 600;
    color: #1f2937;
    margin: 0 0 1rem 0;
    padding-bottom: 0.75rem;
    border-bottom: 2px solid rgba(99, 102, 241, 0.1);
}

.chart-wrapper {
    position: relative;
    height: 300px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.insights-section {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.05) 0%, rgba(139, 92, 246, 0.05) 100%);
    border-radius: 1rem;
    padding: 2rem;
    border: 1px solid rgba(99, 102, 241, 0.1);
}

.insights-title {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    font-size: 1.25rem;
    font-weight: 600;
    color: #1f2937;
    margin: 0 0 1.5rem 0;
}

.insights-title .icon {
    width: 24px;
    height: 24px;
    color: #6366f1;
}

.insights-list {
    display: flex;
    flex-direction: column;
    gap: 1rem;
}

.insight-item {
    display: flex;
    align-items: flex-start;
    gap: 1rem;
    padding: 1rem;
    background: white;
    border-radius: 0.75rem;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    transition: all 0.2s ease;
}

.insight-item:hover {
    transform: translateX(4px);
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.insight-icon {
    font-size: 1.5rem;
    flex-shrink: 0;
}

.insight-text {
    margin: 0;
    color: #374151;
    line-height: 1.6;
    font-size: 0.9375rem;
}

@media (max-width: 768px) {
    .analytics-display {
        padding: 1rem;
    }

    .stats-grid {
        grid-template-columns: 1fr;
    }

    .charts-container {
        grid-template-columns: 1fr;
    }

    .chart-wrapper {
        height: 250px;
    }
}
</style>
