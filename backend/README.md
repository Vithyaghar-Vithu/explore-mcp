# Backend Setup Guide

## Prerequisites

-   Python 3.11 or higher
-   pip (Python package manager)
-   Virtual environment tool (venv)

## Installation Steps

### 1. Navigate to Backend Directory

```bash
cd backend
```

### 2. Create Virtual Environment

**On Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
# Required: Get from https://console.anthropic.com/
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Optional: Huly API credentials (currently using mock data)
HULY_API_URL=https://api.huly.io
HULY_API_TOKEN=your_huly_api_token_here
HULY_WORKSPACE_ID=your_workspace_id_here
```

### 5. Start MCP Servers

**Terminal 1 - Huly MCP Server:**

```bash
python mcp_servers/huly_server.py
```

Server will start on http://localhost:8001

**Terminal 2 - Analytics MCP Server:**

```bash
python mcp_servers/analytics_server.py
```

Server will start on http://localhost:8002

### 6. Start Main Application

**Terminal 3 - MCP Host:**

```bash
cd app
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Or from the backend root:

```bash
python -m uvicorn app.main:app --reload
```

Application will start on http://localhost:8000

## Verify Installation

### Check Health Endpoints

```bash
# Main application
curl http://localhost:8000/api/health

# Huly MCP Server
curl http://localhost:8001/health

# Analytics MCP Server
curl http://localhost:8002/health
```

### Test MCP Tool Discovery

```bash
# List Huly tools
curl -X POST http://localhost:8001/mcp/tools/list

# List Analytics tools
curl -X POST http://localhost:8002/mcp/tools/list
```

### Access API Documentation

Open in browser:

-   Main API: http://localhost:8000/docs
-   Huly Server: http://localhost:8001/docs
-   Analytics Server: http://localhost:8002/docs

## Development Workflow

### Running in Development Mode

The `--reload` flag enables auto-reload on code changes:

```bash
uvicorn app.main:app --reload
```

### Running Tests

```bash
pytest
```

With coverage:

```bash
pytest --cov=app --cov-report=html
```

### Code Formatting

```bash
# Format code
black .

# Check linting
flake8 .

# Type checking
mypy .
```

## Troubleshooting

### Port Already in Use

If ports 8000, 8001, or 8002 are already in use:

```bash
# Change port in command
uvicorn app.main:app --reload --port 8080
```

Or update the port in the respective server file.

### Import Errors

Make sure you're in the correct directory and virtual environment is activated:

```bash
# Should show (venv) in prompt
which python  # Should point to venv/bin/python
```

### Missing Dependencies

```bash
pip install --upgrade -r requirements.txt
```

### API Key Issues

Verify your `.env` file:

```bash
cat .env  # On Windows: type .env
```

Make sure `ANTHROPIC_API_KEY` is set correctly.

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI application
│   ├── mcp/
│   │   ├── host.py          # MCP orchestrator
│   │   └── clients/         # MCP client implementations
│   └── api/
│       └── routes.py        # API endpoints
├── mcp_servers/
│   ├── huly_server.py       # Huly MCP Server
│   └── analytics_server.py  # Analytics MCP Server
├── config/
│   └── settings.py          # Configuration management
├── requirements.txt         # Python dependencies
└── .env                     # Environment variables
```

## Next Steps

After backend is running:

1. Set up the frontend (see `frontend/README.md`)
2. Test the complete flow
3. Review API documentation
4. Explore example queries

## Production Deployment

For production deployment:

1. Use a production ASGI server (Gunicorn + Uvicorn workers)
2. Set up proper logging
3. Configure CORS appropriately
4. Use environment-specific settings
5. Set up monitoring and health checks

See `docs/deployment.md` for detailed production setup.
