# Quick Start Guide

Get the MCP Task Analytics system running in 5 minutes!

## Prerequisites Check

```bash
# Check Python version (need 3.11+)
python --version

# Check Node.js version (need 18+)
node --version

# Check npm
npm --version
```

## Step 1: Clone and Setup Environment

```bash
cd c:\Projects\Exploration\explore-mcp
```

## Step 2: Backend Setup (3 minutes)

### Install Python Dependencies

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Configure API Keys

```powershell
cp .env.example .env
```

Edit `.env` and add your Anthropic API key:

```env
ANTHROPIC_API_KEY=your_key_here
```

Get your API key from: https://console.anthropic.com/

### Start All Backend Services

**Terminal 1 - Huly MCP Server:**

```powershell
python mcp_servers\huly_server.py
```

✅ Should see: "Uvicorn running on http://0.0.0.0:8001"

**Terminal 2 - Analytics MCP Server:**

```powershell
python mcp_servers\analytics_server.py
```

✅ Should see: "Uvicorn running on http://0.0.0.0:8002"

**Terminal 3 - Main Application:**

```powershell
cd app
uvicorn main:app --reload
```

✅ Should see: "Uvicorn running on http://0.0.0.0:8000"

## Step 3: Frontend Setup (2 minutes)

**Terminal 4:**

```powershell
cd ..\frontend
npm install
npm run dev
```

✅ Should see: "Local: http://localhost:5173/"

## Step 4: Test the Application

1. Open browser: http://localhost:5173
2. Wait for "Connected" status in header
3. Try these example queries:

### Example 1: Weekly Analytics

```
What tasks were completed this week on ProjectX? How many are critical bugs?
```

Expected: Analytics dashboard with charts showing:

-   Task completion status
-   Bug vs feature distribution
-   Critical bugs breakdown

### Example 2: Team Evaluation

```
Evaluate team_member1 and team_member2 on their monthly progress
```

Expected: Comparison cards showing:

-   Individual performance metrics
-   Completion rates
-   Bugs fixed vs features delivered
-   Top performer badge

## Verify Everything is Working

### Backend Health Checks

```powershell
# Main API
curl http://localhost:8000/api/health

# Huly Server
curl http://localhost:8001/health

# Analytics Server
curl http://localhost:8002/health
```

All should return `{"status": "healthy"}`

### API Documentation

Open in browser:

-   Main API: http://localhost:8000/docs
-   Huly Server: http://localhost:8001/docs
-   Analytics Server: http://localhost:8002/docs

## Troubleshooting

### "Port already in use"

Kill the process using the port or change ports in the code.

### "Module not found"

Make sure virtual environment is activated:

```powershell
venv\Scripts\activate
```

### "WebSocket connection failed"

1. Check all 3 backend services are running
2. Verify no firewall blocking
3. Check browser console for errors

### "API key error"

1. Verify `.env` file exists in `backend/` directory
2. Check `ANTHROPIC_API_KEY` is set correctly
3. Restart the main application

## What's Next?

-   **Explore the UI**: Try different queries and see the analytics
-   **Check the Code**: Review the MCP architecture implementation
-   **Read the Docs**: See `docs/architecture.md` for detailed explanation
-   **Customize**: Modify the mock data in `huly_server.py` to test different scenarios

## Architecture Overview

```
┌─────────────────┐
│  Vue.js Frontend│  ← You interact here
│  (Port 5173)    │
└────────┬────────┘
         │ WebSocket
         ↓
┌─────────────────┐
│   MCP Host      │  ← Orchestrates everything
│   (Port 8000)   │
└────┬───────┬────┘
     │       │
     ↓       ↓
┌─────────┐ ┌──────────────┐
│  Huly   │ │  Analytics   │  ← MCP Servers
│  Server │ │  Server      │
│ (8001)  │ │  (8002)      │
└─────────┘ └──────────────┘
```

## Key Features Demonstrated

✅ **MCP Protocol**: Clean server separation  
✅ **AI Integration**: Claude for natural language  
✅ **Real-time**: WebSocket communication  
✅ **Analytics**: Chart.js visualizations  
✅ **Modern UI**: Vue 3 + TypeScript  
✅ **Type Safety**: Full TypeScript coverage

## Support

-   **Issues**: Check `backend/README.md` and `frontend/README.md`
-   **Architecture**: See `docs/architecture.md`
-   **Examples**: Try the suggestion chips in the UI

Enjoy exploring MCP Task Analytics! 🚀
