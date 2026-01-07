/**
 * API Service
 * Handles HTTP communication with the backend
 */
import axios from 'axios'

class ApiService {
    constructor() {
        this.client = axios.create({
            baseURL: '/api',
            timeout: 30000,
            headers: {
                'Content-Type': 'application/json'
            }
        })

        // Response interceptor for error handling
        this.client.interceptors.response.use(
            (response) => response,
            (error) => {
                console.error('API Error:', error)
                return Promise.reject(error)
            }
        )
    }

    /**
     * Health check
     */
    async healthCheck() {
        const response = await this.client.get('/health')
        return response.data
    }

    /**
     * Get available MCP tools
     */
    async getTools() {
        const response = await this.client.get('/tools')
        return response.data
    }

    /**
     * Send a chat query
     */
    async sendQuery(query, sessionId = 'default') {
        const response = await this.client.post('/chat', {
            query,
            session_id: sessionId
        })
        return response.data
    }
}

export const apiService = new ApiService()
export default apiService
