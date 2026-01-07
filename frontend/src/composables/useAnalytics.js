/**
 * Analytics Composable
 * Processes analytics data for visualization
 */
import { computed } from 'vue'

export function useAnalytics(data) {
    /**
     * Prepare chart data for weekly analytics
     */
    const weeklyChartData = computed(() => {
        const analytics = data.value?.analytics
        if (!analytics) return null

        return {
            taskCompletion: {
                labels: ['Completed', 'In Progress'],
                datasets: [{
                    label: 'Tasks',
                    data: [analytics.completed_tasks, analytics.in_progress_tasks],
                    backgroundColor: ['#10b981', '#f59e0b'],
                    borderColor: ['#059669', '#d97706'],
                    borderWidth: 2
                }]
            },
            taskTypes: {
                labels: ['Bugs', 'Features'],
                datasets: [{
                    label: 'Task Types',
                    data: [analytics.total_bugs, analytics.total_features],
                    backgroundColor: ['#ef4444', '#3b82f6'],
                    borderColor: ['#dc2626', '#2563eb'],
                    borderWidth: 2
                }]
            },
            criticalBugs: {
                labels: ['Completed', 'Pending'],
                datasets: [{
                    label: 'Critical Bugs',
                    data: [analytics.critical_bugs_completed, analytics.critical_bugs_pending],
                    backgroundColor: ['#10b981', '#ef4444'],
                    borderColor: ['#059669', '#dc2626'],
                    borderWidth: 2
                }]
            }
        }
    })

    /**
     * Prepare chart data for member evaluation
     */
    const evaluationChartData = computed(() => {
        const evaluation = data.value?.evaluation
        if (!evaluation || !evaluation.evaluations) return null

        const members = evaluation.evaluations.map(e => e.member_name)
        const completionRates = evaluation.evaluations.map(e => e.completion_rate)
        const consistencyScores = evaluation.evaluations.map(e => e.consistency_score)
        const bugsFixed = evaluation.evaluations.map(e => e.bugs_fixed)
        const featuresDelivered = evaluation.evaluations.map(e => e.features_delivered)

        return {
            completionRates: {
                labels: members,
                datasets: [{
                    label: 'Completion Rate (%)',
                    data: completionRates,
                    backgroundColor: 'rgba(59, 130, 246, 0.5)',
                    borderColor: '#3b82f6',
                    borderWidth: 2
                }]
            },
            consistencyScores: {
                labels: members,
                datasets: [{
                    label: 'Consistency Score',
                    data: consistencyScores,
                    backgroundColor: 'rgba(16, 185, 129, 0.5)',
                    borderColor: '#10b981',
                    borderWidth: 2
                }]
            },
            taskBreakdown: {
                labels: members,
                datasets: [
                    {
                        label: 'Bugs Fixed',
                        data: bugsFixed,
                        backgroundColor: 'rgba(239, 68, 68, 0.5)',
                        borderColor: '#ef4444',
                        borderWidth: 2
                    },
                    {
                        label: 'Features Delivered',
                        data: featuresDelivered,
                        backgroundColor: 'rgba(59, 130, 246, 0.5)',
                        borderColor: '#3b82f6',
                        borderWidth: 2
                    }
                ]
            }
        }
    })

    /**
     * Get summary statistics
     */
    const summaryStats = computed(() => {
        if (data.value?.analytics) {
            const analytics = data.value.analytics
            return {
                type: 'weekly',
                stats: [
                    { label: 'Total Tasks', value: analytics.total_tasks, color: 'blue' },
                    { label: 'Completed', value: analytics.completed_tasks, color: 'green' },
                    { label: 'Critical Bugs', value: analytics.critical_bugs_total, color: 'red' },
                    { label: 'Completion Rate', value: `${analytics.completion_rate}%`, color: 'purple' }
                ]
            }
        }

        if (data.value?.evaluation) {
            const evaluation = data.value.evaluation
            const totalTasks = evaluation.evaluations.reduce((sum, e) => sum + e.total_tasks, 0)
            const avgCompletion = evaluation.evaluations.reduce((sum, e) => sum + e.completion_rate, 0) / evaluation.evaluations.length

            return {
                type: 'evaluation',
                stats: [
                    { label: 'Team Members', value: evaluation.evaluations.length, color: 'blue' },
                    { label: 'Total Tasks', value: totalTasks, color: 'purple' },
                    { label: 'Avg Completion', value: `${avgCompletion.toFixed(1)}%`, color: 'green' },
                    { label: 'Top Performer', value: evaluation.top_performer, color: 'yellow' }
                ]
            }
        }

        return null
    })

    return {
        weeklyChartData,
        evaluationChartData,
        summaryStats
    }
}
