"""
Huly MCP Server
Implements MCP protocol to fetch task data from Huly Task Tracker API.
This server provides tools for retrieving tasks but does NOT perform analytics.
"""
import asyncio
import json
from datetime import datetime
from typing import Any, Dict, List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Huly MCP Server", version="1.0.0")

# Configuration
HULY_API_URL = os.getenv("HULY_API_URL", "https://api.huly.io")
HULY_API_TOKEN = os.getenv("HULY_API_TOKEN", "")
HULY_WORKSPACE_ID = os.getenv("HULY_WORKSPACE_ID", "")


# MCP Protocol Models
class ToolDefinition(BaseModel):
    """MCP Tool definition."""
    name: str
    description: str
    inputSchema: Dict[str, Any]


class ToolListResponse(BaseModel):
    """Response for tools/list endpoint."""
    tools: List[ToolDefinition]


class ToolCallRequest(BaseModel):
    """Request for tools/call endpoint."""
    name: str
    arguments: Dict[str, Any]


class ToolCallResponse(BaseModel):
    """Response for tools/call endpoint."""
    content: List[Dict[str, Any]]
    isError: bool = False


# Task Models
class Task(BaseModel):
    """Task data model."""
    id: str
    title: str
    status: str
    priority: str
    assignee: Optional[str] = None
    created_date: str
    completed_date: Optional[str] = None
    task_type: str  # "bug" or "feature"
    is_critical: bool = False
    project: str


# MCP Tool Definitions
TOOLS = [
    ToolDefinition(
        name="get_tasks_for_week",
        description="Fetch all tasks for a project within a specific week date range",
        inputSchema={
            "type": "object",
            "properties": {
                "project_name": {
                    "type": "string",
                    "description": "Name of the project"
                },
                "from_date": {
                    "type": "string",
                    "description": "Start date in YYYY-MM-DD format"
                },
                "to_date": {
                    "type": "string",
                    "description": "End date in YYYY-MM-DD format"
                }
            },
            "required": ["project_name", "from_date", "to_date"]
        }
    ),
    ToolDefinition(
        name="get_tasks_by_assignee",
        description="Fetch tasks assigned to specific team members within a date range",
        inputSchema={
            "type": "object",
            "properties": {
                "project_name": {
                    "type": "string",
                    "description": "Name of the project"
                },
                "assignees": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of assignee usernames or IDs"
                },
                "from_date": {
                    "type": "string",
                    "description": "Start date in YYYY-MM-DD format"
                },
                "to_date": {
                    "type": "string",
                    "description": "End date in YYYY-MM-DD format"
                }
            },
            "required": ["project_name", "assignees", "from_date", "to_date"]
        }
    )
]


# Huly API Integration
async def fetch_huly_tasks(
    project_name: str,
    from_date: str,
    to_date: str,
    assignees: Optional[List[str]] = None
) -> List[Task]:
    """
    Fetch tasks from Huly API.
    This is a mock implementation - replace with actual Huly API calls.
    """
    # Mock data for demonstration
    # In production, this would make actual API calls to Huly
    mock_tasks = [
        Task(
            id="TASK-001",
            title="Fix critical login bug",
            status="completed",
            priority="high",
            assignee="team_member1",
            created_date="2026-01-02",
            completed_date="2026-01-04",
            task_type="bug",
            is_critical=True,
            project=project_name
        ),
        Task(
            id="TASK-002",
            title="Implement user dashboard",
            status="completed",
            priority="medium",
            assignee="team_member2",
            created_date="2026-01-01",
            completed_date="2026-01-05",
            task_type="feature",
            is_critical=False,
            project=project_name
        ),
        Task(
            id="TASK-003",
            title="Fix database connection timeout",
            status="in_progress",
            priority="high",
            assignee="team_member1",
            created_date="2026-01-03",
            completed_date=None,
            task_type="bug",
            is_critical=True,
            project=project_name
        ),
        Task(
            id="TASK-004",
            title="Add export functionality",
            status="completed",
            priority="low",
            assignee="team_member2",
            created_date="2026-01-02",
            completed_date="2026-01-06",
            task_type="feature",
            is_critical=False,
            project=project_name
        ),
        Task(
            id="TASK-005",
            title="Fix UI rendering issue",
            status="completed",
            priority="medium",
            assignee="team_member1",
            created_date="2026-01-04",
            completed_date="2026-01-05",
            task_type="bug",
            is_critical=False,
            project=project_name
        )
    ]
    
    # Filter by assignees if specified
    if assignees:
        mock_tasks = [t for t in mock_tasks if t.assignee in assignees]
    
    return mock_tasks


# Tool Handlers
async def handle_get_tasks_for_week(arguments: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Handle get_tasks_for_week tool call."""
    project_name = arguments["project_name"]
    from_date = arguments["from_date"]
    to_date = arguments["to_date"]
    
    tasks = await fetch_huly_tasks(project_name, from_date, to_date)
    
    return [task.model_dump() for task in tasks]


async def handle_get_tasks_by_assignee(arguments: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Handle get_tasks_by_assignee tool call."""
    project_name = arguments["project_name"]
    assignees = arguments["assignees"]
    from_date = arguments["from_date"]
    to_date = arguments["to_date"]
    
    tasks = await fetch_huly_tasks(project_name, from_date, to_date, assignees)
    
    return [task.model_dump() for task in tasks]


# MCP Protocol Endpoints
@app.post("/mcp/tools/list", response_model=ToolListResponse)
async def list_tools():
    """
    MCP Protocol: List available tools.
    Returns all tools this server provides.
    """
    return ToolListResponse(tools=TOOLS)


@app.post("/mcp/tools/call", response_model=ToolCallResponse)
async def call_tool(request: ToolCallRequest):
    """
    MCP Protocol: Execute a tool.
    Routes the call to the appropriate handler based on tool name.
    """
    try:
        if request.name == "get_tasks_for_week":
            result = await handle_get_tasks_for_week(request.arguments)
        elif request.name == "get_tasks_by_assignee":
            result = await handle_get_tasks_by_assignee(request.arguments)
        else:
            raise HTTPException(status_code=404, detail=f"Tool '{request.name}' not found")
        
        return ToolCallResponse(
            content=[{
                "type": "text",
                "text": json.dumps(result, indent=2)
            }],
            isError=False
        )
    except Exception as e:
        return ToolCallResponse(
            content=[{
                "type": "text",
                "text": f"Error executing tool: {str(e)}"
            }],
            isError=True
        )


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "server": "Huly MCP Server",
        "version": "1.0.0"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
