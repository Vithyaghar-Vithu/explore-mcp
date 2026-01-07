# 🎯 Getting Started with MCP Task Analytics

Welcome! This guide will help you get the MCP Task Analytics system up and running.

## 📋 What You'll Need

### Required

-   ✅ **Python 3.11+** - [Download](https://www.python.org/downloads/)
-   ✅ **Node.js 18+** - [Download](https://nodejs.org/)
-   ✅ **Anthropic API Key** - [Get one here](https://console.anthropic.com/)

### Optional

-   Git for version control
-   VS Code or your favorite IDE
-   Postman for API testing

---

## 🚀 Installation (Choose Your Path)

### Option 1: Automated Setup (Recommended)

#### Backend

```powershell
cd backend
.\setup.ps1
```

Then edit `.env` and add your `ANTHROPIC_API_KEY`.

#### Frontend

```powershell
cd frontend
npm install
```

### Option 2: Manual Setup

See `QUICKSTART.md` for detailed manual setup instructions.

---

## 🏃 Running the Application

You need **4 terminal windows** (or use a terminal multiplexer like tmux):

### Terminal 1: Huly MCP Server

```powershell
cd backend
venv\Scripts\activate
python mcp_servers\huly_server.py
```

✅ Wait for: `Uvicorn running on http://0.0.0.0:8001`

### Terminal 2: Analytics MCP Server

```powershell
cd backend
venv\Scripts\activate
python mcp_servers\analytics_server.py
```

✅ Wait for: `Uvicorn running on http://0.0.0.0:8002`

### Terminal 3: MCP Host Application

```powershell
cd backend\app
..\venv\Scripts\activate
uvicorn main:app --reload
```

✅ Wait for: `Uvicorn running on http://0.0.0.0:8000`

### Terminal 4: Frontend

```powershell
cd frontend
npm run dev
```

✅ Wait for: `Local: http://localhost:5173/`

---

## 🌐 Access the Application

Open your browser and navigate to:

```
http://localhost:5173
```

You should see:

-   Beautiful gradient header
-   "Connected" status indicator (green dot)
-   Chat input with suggestion chips

---

## 💬 Try Your First Query

### Example 1: Weekly Analytics

Type or click:

```
What tasks were completed this week on ProjectX? How many are critical bugs?
```

**What you'll see:**

1. Your message appears in a purple bubble
2. "Processing..." indicator
3. AI response with narrative
4. Analytics dashboard with:
    - Summary stats (Total tasks, Completed, Critical bugs, Completion rate)
    - Three charts (Task completion, Task types, Critical bugs)
    - Color-coded visualizations

### Example 2: Team Evaluation

Type:

```
Evaluate team_member1 and team_member2 on their monthly progress
```

**What you'll see:**

1. Processing indicator
2. AI narrative response
3. Comparison cards for each team member showing:
    - Avatar with initials
    - Consistency score (circular progress)
    - Metrics (tasks completed, bugs fixed, features delivered)
    - Completion rate progress bar
    - Top performer badge (if applicable)
4. Comparative charts
5. Key insights section

---

## 🔍 Verify Everything Works

### Backend Health Checks

Open new terminal and run:

```powershell
# Test main API
curl http://localhost:8000/api/health

# Test Huly server
curl http://localhost:8001/health

# Test Analytics server
curl http://localhost:8002/health
```

All should return `{"status": "healthy"}`

### API Documentation

Visit these URLs in your browser:

-   **Main API**: http://localhost:8000/docs
-   **Huly Server**: http://localhost:8001/docs
-   **Analytics Server**: http://localhost:8002/docs

You'll see interactive Swagger UI documentation.

### WebSocket Connection

In the frontend:

-   Look for green "Connected" status in header
-   If red "Disconnected", check that all backend services are running

---

## 🎨 Understanding the UI

### Header

-   **Logo**: MCP Task Analytics branding
-   **Connection Status**: Green = connected, Red = disconnected
-   **Clear Chat**: Trash icon to reset conversation

### Chat Area

-   **User messages**: Purple gradient bubbles on right
-   **AI responses**: White bubbles on left with avatar
-   **System messages**: Blue gradient bubbles
-   **Error messages**: Red gradient bubbles

### Input Area

-   **Textarea**: Auto-expands as you type
-   **Send button**: Purple gradient, glows when active
-   **Suggestion chips**: Quick query templates

### Analytics Display

-   **Stat cards**: Color-coded metrics with hover effects
-   **Charts**: Interactive Chart.js visualizations
-   **Insights**: Key findings with lightbulb icons

---

## 🛠️ Troubleshooting

### "Port already in use"

**Problem**: Another process is using ports 8000, 8001, 8002, or 5173

**Solution**:

```powershell
# Find and kill process on Windows
netstat -ano | findstr :8000
taskkill /PID <process_id> /F
```

### "Module not found" (Python)

**Problem**: Virtual environment not activated or dependencies not installed

**Solution**:

```powershell
cd backend
venv\Scripts\activate
pip install -r requirements.txt
```

### "Cannot find module" (Node.js)

**Problem**: npm dependencies not installed

**Solution**:

```powershell
cd frontend
rm -rf node_modules
npm install
```

### "WebSocket connection failed"

**Problem**: Backend not running or firewall blocking

**Solution**:

1. Verify all 3 backend services are running
2. Check browser console for specific error
3. Temporarily disable firewall to test
4. Verify no proxy interfering with WebSocket

### "Anthropic API error"

**Problem**: Invalid or missing API key

**Solution**:

1. Check `.env` file exists in `backend/` directory
2. Verify `ANTHROPIC_API_KEY` is set correctly
3. Get new key from https://console.anthropic.com/
4. Restart the main application (Terminal 3)

### Charts not displaying

**Problem**: Chart.js not loaded or data format issue

**Solution**:

1. Check browser console for errors
2. Verify frontend dependencies installed
3. Hard refresh browser (Ctrl+Shift+R)

---

## 📚 Next Steps

### Explore the Code

**Backend**:

-   `backend/app/mcp/host.py` - See how MCP orchestration works
-   `backend/mcp_servers/` - Understand MCP server implementation
-   `backend/app/api/routes.py` - Review API endpoints

**Frontend**:

-   `frontend/src/components/ChatInterface.vue` - Main UI component
-   `frontend/src/composables/useChat.ts` - WebSocket logic
-   `frontend/src/composables/useAnalytics.ts` - Chart data processing

### Customize the Data

Edit `backend/mcp_servers/huly_server.py`:

-   Modify `mock_tasks` array to add your own test data
-   Change task properties (status, priority, assignee, etc.)
-   Add more tasks to test different scenarios

### Experiment with Queries

Try variations:

-   "Show me all bugs from last week"
-   "How is team_member1 performing?"
-   "What's the completion rate for ProjectX?"

### Review Architecture

Read `docs/architecture.md` for detailed explanation of:

-   MCP protocol implementation
-   Data flow diagrams
-   Component responsibilities
-   Design principles

---

## 🎓 Learning Resources

### MCP (Model Context Protocol)

-   Official MCP specification
-   MCP best practices
-   Example implementations

### Technologies Used

-   [FastAPI Documentation](https://fastapi.tiangolo.com/)
-   [Vue 3 Documentation](https://vuejs.org/)
-   [TypeScript Handbook](https://www.typescriptlang.org/docs/)
-   [Chart.js Documentation](https://www.chartjs.org/)
-   [Anthropic Claude API](https://docs.anthropic.com/)

---

## 🤝 Getting Help

### Documentation

1. **README.md** - Project overview
2. **QUICKSTART.md** - Quick setup guide
3. **backend/README.md** - Backend details
4. **frontend/README.md** - Frontend details
5. **docs/architecture.md** - Architecture deep dive

### Common Issues

-   Check terminal outputs for error messages
-   Review browser console (F12) for frontend errors
-   Verify all services are running on correct ports
-   Ensure API key is configured correctly

---

## 🎉 Success Checklist

Before you start developing, verify:

-   [ ] All 4 terminals running without errors
-   [ ] Frontend shows "Connected" status
-   [ ] Example query returns analytics
-   [ ] Charts display correctly
-   [ ] No errors in browser console
-   [ ] API docs accessible at /docs endpoints
-   [ ] Health checks return "healthy"

---

## 🚀 You're Ready!

Congratulations! You now have a fully functional MCP-based task analytics system.

**What you've achieved:**
✅ Set up a multi-server MCP architecture  
✅ Integrated Claude AI for natural language  
✅ Built a real-time WebSocket application  
✅ Created beautiful data visualizations  
✅ Implemented enterprise-ready patterns

**Happy coding! 🎊**

---

## 📞 Support

For issues or questions:

1. Check the troubleshooting section above
2. Review the documentation files
3. Examine error messages carefully
4. Verify all prerequisites are met

Remember: The system uses **mock data** by default. To connect to real Huly API, update the credentials in `.env` and modify `huly_server.py` to make actual API calls.
