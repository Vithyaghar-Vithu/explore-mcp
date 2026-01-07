# MCP Task Analytics System

A full-stack application demonstrating the Model Context Protocol (MCP) architecture for AI-driven task analytics and team evaluation.

## Architecture Overview

This system showcases enterprise-ready AI architecture with:

-   **MCP Host**: FastAPI backend orchestrating multiple MCP servers
-   **MCP Servers**: Specialized servers for data fetching (Huly) and analytics
-   **AI Integration**: Claude API for natural language understanding
-   **Frontend**: Vue.js 3 chat interface for intuitive interactions

## Tech Stack

### Backend

-   Python 3.11+
-   FastAPI
-   Anthropic SDK (Claude API)
-   MCP Protocol Implementation

### Frontend

-   Vue.js 3
-   TypeScript
-   Vite
-   Chart.js for visualizations

## Project Structure

```
explore-mcp/
├── backend/
│   ├── app/                    # Main FastAPI application
│   │   ├── main.py            # Entry point
│   │   ├── mcp/               # MCP orchestration
│   │   │   ├── host.py        # MCP host logic
│   │   │   └── clients/       # MCP client implementations
│   │   └── api/               # API routes
│   ├── mcp_servers/           # MCP server implementations
│   │   ├── huly_server.py     # Huly API integration
│   │   └── analytics_server.py # Analytics processing
│   └── config/                # Configuration
├── frontend/
│   └── src/
│       ├── components/        # Vue components
│       ├── composables/       # Composition API logic
│       ├── services/          # API services
│       └── types/             # TypeScript definitions
└── docs/
    └── architecture.md        # Detailed architecture docs
```

## Key Features

### Use Case 1: Weekly Team Analytics

Ask natural language questions like:

> "What tasks were completed this week on ProjectX? How many are critical bugs?"

Get structured analytics with:

-   Task completion metrics
-   Bug vs feature breakdown
-   Critical bug analysis
-   Visual charts

### Use Case 2: Monthly Team Evaluation

Query team performance:

> "Evaluate team_member1 and team_member2 on their monthly progress"

Receive comparative analysis:

-   Task throughput metrics
-   Bug handling performance
-   Consistency scores
-   Narrative feedback

## MCP Architecture Principles

This project demonstrates:

1. **Separation of Concerns**: Data fetching vs analytics processing
2. **Multi-Server Orchestration**: Host coordinates multiple specialized servers
3. **Vendor-Neutral AI**: Claude integration through clean abstraction
4. **Security**: Host-controlled LLM access with consent management
5. **Extensibility**: Easy to add new data sources (Jira, GitHub, etc.)

## Getting Started

### Prerequisites

-   Python 3.11+
-   Node.js 18+
-   Huly Task Tracker API credentials
-   Anthropic API key

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env with your API keys

# Run MCP servers
python mcp_servers/huly_server.py
python mcp_servers/analytics_server.py

# Run main application
uvicorn app.main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

## Development Workflow

1. **Start MCP Servers**: Run both Huly and Analytics servers
2. **Start Backend**: Launch FastAPI application
3. **Start Frontend**: Run Vite dev server
4. **Test**: Access http://localhost:5173

## API Documentation

Once running, visit:

-   FastAPI Docs: http://localhost:8000/docs
-   Health Check: http://localhost:8000/api/health

## Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm run test
```

## Deployment

See `docs/deployment.md` for production deployment instructions.

## License

MIT

## Contributing

See `CONTRIBUTING.md` for guidelines.
