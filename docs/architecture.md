# MCP Task Analytics - Architecture Documentation

## System Overview

The MCP Task Analytics system demonstrates enterprise-grade AI architecture using the **Model Context Protocol (MCP)** to create a clean separation between data sources, analytics processing, and AI-driven natural language interfaces.

## Architecture Diagram

```mermaid
graph TB
    subgraph "Frontend Layer"
        UI[Vue.js Chat Interface]
        WS[WebSocket Connection]
    end

    subgraph "MCP Host - FastAPI Backend"
        API[API Routes]
        HOST[MCP Host Orchestrator]
        CLAUDE[Claude AI Integration]
        HC[Huly MCP Client]
        AC[Analytics MCP Client]
    end

    subgraph "MCP Servers"
        HS[Huly MCP Server]
        AS[Analytics MCP Server]
    end

    subgraph "External Services"
        HULY[Huly Task Tracker API]
        ANTHROPIC[Anthropic Claude API]
    end

    UI -->|User Query| WS
    WS -->|WebSocket| API
    API --> HOST
    HOST -->|Intent Parsing| CLAUDE
    HOST -->|Fetch Tasks| HC
    HOST -->|Process Analytics| AC
    HOST -->|Generate Narrative| CLAUDE

    HC -->|MCP Protocol| HS
    AC -->|MCP Protocol| AS

    HS -->|HTTP| HULY
    CLAUDE -->|API| ANTHROPIC

    HOST -->|Results| API
    API -->|WebSocket| WS
    WS -->|Display| UI

    style UI fill:#6366f1,color:#fff
    style HOST fill:#8b5cf6,color:#fff
    style HS fill:#10b981,color:#fff
    style AS fill:#f59e0b,color:#fff
```

## Component Responsibilities

### 1. Frontend (Vue.js + TypeScript)

**Purpose**: Provide an intuitive chat interface for natural language queries

**Key Components**:

-   `ChatInterface.vue`: Main application container
-   `MessageList.vue`: Display conversation history
-   `QueryInput.vue`: User input with suggestions
-   `AnalyticsDisplay.vue`: Visualize analytics with Chart.js
-   `EvaluationCard.vue`: Display team member evaluations

**Technologies**:

-   Vue 3 Composition API
-   TypeScript for type safety
-   Chart.js for data visualization
-   WebSocket for real-time communication

### 2. MCP Host (FastAPI Backend)

**Purpose**: Orchestrate MCP clients, manage AI interactions, and serve as the central intelligence

**Key Modules**:

-   `main.py`: FastAPI application entry point
-   `host.py`: MCP orchestration logic
-   `routes.py`: HTTP and WebSocket endpoints
-   `huly_client.py`: Client for Huly MCP Server
-   `analytics_client.py`: Client for Analytics MCP Server

**Workflow**:

1. Receive user query via WebSocket
2. Parse intent using Claude AI
3. Fetch data from Huly MCP Server
4. Process data through Analytics MCP Server
5. Generate natural language response with Claude
6. Return results to frontend

### 3. Huly MCP Server

**Purpose**: Provide task data from Huly Task Tracker API

**MCP Tools**:

-   `get_tasks_for_week`: Fetch tasks for a date range
-   `get_tasks_by_assignee`: Fetch tasks for specific team members

**Key Principle**: **Data fetching only** - no analytics or processing

**Implementation**:

-   FastAPI server on port 8001
-   MCP protocol endpoints (`/mcp/tools/list`, `/mcp/tools/call`)
-   Huly API integration (currently mocked for demo)

### 4. Analytics MCP Server

**Purpose**: Process task data and compute metrics

**MCP Tools**:

-   `analyze_weekly_team_tasks`: Compute weekly analytics
-   `evaluate_monthly_progress`: Evaluate team member performance

**Key Principle**: **Processing only** - never fetches data directly

**Metrics Computed**:

-   Task completion rates
-   Bug vs feature distribution
-   Critical bug analysis
-   Team member consistency scores
-   Comparative evaluations

**Implementation**:

-   FastAPI server on port 8002
-   Pure analytics logic
-   No external API dependencies

## Data Flow Examples

### Use Case 1: Weekly Analytics

```
User: "What tasks were completed this week on ProjectX?"
  ↓
MCP Host: Parse intent → Extract project name, date range
  ↓
Huly Client → Huly Server: get_tasks_for_week(ProjectX, 2026-01-01, 2026-01-06)
  ↓
Huly Server → Huly API: Fetch tasks
  ↓
Huly Server → Huly Client: Return task list
  ↓
Analytics Client → Analytics Server: analyze_weekly_team_tasks(task_list)
  ↓
Analytics Server: Compute metrics (completion rate, bug count, etc.)
  ↓
Analytics Server → Analytics Client: Return analytics
  ↓
MCP Host → Claude: Generate narrative from analytics
  ↓
MCP Host → Frontend: Send results + narrative
  ↓
Frontend: Display charts and insights
```

### Use Case 2: Team Member Evaluation

```
User: "Evaluate team_member1 and team_member2"
  ↓
MCP Host: Parse intent → Extract member names, date range
  ↓
Huly Client → Huly Server: get_tasks_by_assignee(ProjectX, [member1, member2], dates)
  ↓
Huly Server → Huly API: Fetch tasks for members
  ↓
Analytics Client → Analytics Server: evaluate_monthly_progress(member_tasks)
  ↓
Analytics Server: Compute individual metrics + comparative analysis
  ↓
MCP Host → Claude: Generate evaluation narrative
  ↓
Frontend: Display evaluation cards with metrics
```

## MCP Protocol Implementation

### Tool Discovery

```http
POST /mcp/tools/list
Response:
{
  "tools": [
    {
      "name": "get_tasks_for_week",
      "description": "Fetch tasks for a date range",
      "inputSchema": { ... }
    }
  ]
}
```

### Tool Invocation

```http
POST /mcp/tools/call
Request:
{
  "name": "get_tasks_for_week",
  "arguments": {
    "project_name": "ProjectX",
    "from_date": "2026-01-01",
    "to_date": "2026-01-06"
  }
}

Response:
{
  "content": [
    {
      "type": "text",
      "text": "[{task1}, {task2}, ...]"
    }
  ],
  "isError": false
}
```

## Key Design Principles

### 1. Separation of Concerns

-   **Huly Server**: Data fetching only
-   **Analytics Server**: Processing only
-   **MCP Host**: Orchestration and AI integration

### 2. Vendor Neutrality

-   Easy to swap Huly for Jira, GitHub, etc.
-   Analytics server reusable across data sources
-   AI provider can be changed (Claude → GPT-4, etc.)

### 3. Security

-   API keys managed in backend only
-   Host controls all LLM access
-   No direct frontend-to-AI communication

### 4. Extensibility

-   Add new MCP servers without changing existing code
-   New tools discovered automatically
-   Modular client architecture

### 5. Scalability

-   Each MCP server can scale independently
-   Stateless design for horizontal scaling
-   WebSocket for efficient real-time communication

## Technology Stack Summary

| Layer        | Technology         | Purpose                     |
| ------------ | ------------------ | --------------------------- |
| Frontend     | Vue 3 + TypeScript | User interface              |
| UI Framework | Vite               | Build tool                  |
| Charts       | Chart.js           | Data visualization          |
| Backend      | FastAPI            | API server                  |
| AI           | Claude 3.5 Sonnet  | Natural language processing |
| Protocol     | MCP (JSON-RPC)     | Server communication        |
| Data Source  | Huly API           | Task management             |

## Deployment Architecture

### Development

```
Terminal 1: python mcp_servers/huly_server.py       (Port 8001)
Terminal 2: python mcp_servers/analytics_server.py  (Port 8002)
Terminal 3: uvicorn app.main:app --reload           (Port 8000)
Terminal 4: npm run dev                             (Port 5173)
```

### Production

-   Frontend: Static hosting (Vercel, Netlify)
-   Backend: Container deployment (Docker, Kubernetes)
-   MCP Servers: Separate services with load balancing
-   Database: Add persistent storage for chat history

## Future Enhancements

1. **Additional Data Sources**

    - GitHub MCP Server (pull requests, issues)
    - Jira MCP Server
    - CI/CD MCP Server (build metrics)

2. **Advanced Analytics**

    - Trend analysis over time
    - Predictive analytics
    - Team velocity calculations

3. **Enhanced AI Features**

    - Multi-turn conversations
    - Context retention
    - Proactive insights

4. **Collaboration**
    - Multi-user support
    - Shared dashboards
    - Export reports

## Conclusion

This architecture demonstrates how MCP transforms AI applications from simple API-calling scripts into well-architected, maintainable, and extensible systems. The clear separation of concerns, vendor neutrality, and modular design make it easy to add new capabilities while maintaining system integrity.
