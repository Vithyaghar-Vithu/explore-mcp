"""
API Routes
Defines all HTTP and WebSocket endpoints for the application.
"""
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, HTTPException
from pydantic import BaseModel
from typing import Any, Dict, List
import json

from app.mcp.host import MCPHost

router = APIRouter(prefix="/api")

# Global MCP Host instance
mcp_host: MCPHost = None


class ChatRequest(BaseModel):
    """Chat request model."""
    query: str
    session_id: str = "default"


class ChatResponse(BaseModel):
    """Chat response model."""
    success: bool
    data: Dict[str, Any] = None
    error: str = None


class ToolsResponse(BaseModel):
    """Tools discovery response."""
    tools: Dict[str, List[Dict[str, Any]]]


def get_mcp_host() -> MCPHost:
    """Get or create MCP Host instance."""
    global mcp_host
    if mcp_host is None:
        mcp_host = MCPHost()
    return mcp_host


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "MCP Task Analytics API",
        "version": "1.0.0"
    }


@router.get("/tools", response_model=ToolsResponse)
async def list_tools():
    """
    List all available MCP tools from connected servers.
    """
    try:
        host = get_mcp_host()
        tools = await host.discover_all_tools()
        return ToolsResponse(tools=tools)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to discover tools: {str(e)}")


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process a chat query and return analytics/evaluation results.
    
    Args:
        request: Chat request with user query
        
    Returns:
        Chat response with results
    """
    try:
        host = get_mcp_host()
        result = await host.process_query(request.query)
        
        if result["success"]:
            return ChatResponse(success=True, data=result)
        else:
            return ChatResponse(
                success=False,
                error=result.get("error", "Unknown error"),
                data=result
            )
    except Exception as e:
        return ChatResponse(
            success=False,
            error=str(e)
        )


# WebSocket connection manager
class ConnectionManager:
    """Manages WebSocket connections."""
    
    def __init__(self):
        self.active_connections: List[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        """Accept and store WebSocket connection."""
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        """Remove WebSocket connection."""
        self.active_connections.remove(websocket)
    
    async def send_message(self, message: dict, websocket: WebSocket):
        """Send message to specific WebSocket."""
        await websocket.send_json(message)


manager = ConnectionManager()


@router.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """
    WebSocket endpoint for real-time chat.
    
    Accepts JSON messages with format:
    {
        "type": "query",
        "query": "user question here"
    }
    
    Sends responses with format:
    {
        "type": "response",
        "success": true,
        "data": {...}
    }
    """
    await manager.connect(websocket)
    host = get_mcp_host()
    
    try:
        # Send welcome message
        await manager.send_message({
            "type": "system",
            "message": "Connected to MCP Task Analytics. Ask me about your team's tasks!"
        }, websocket)
        
        while True:
            # Receive message
            data = await websocket.receive_json()
            
            if data.get("type") == "query":
                query = data.get("query", "")
                
                if not query:
                    await manager.send_message({
                        "type": "error",
                        "message": "Query cannot be empty"
                    }, websocket)
                    continue
                
                # Send processing indicator
                await manager.send_message({
                    "type": "processing",
                    "message": "Processing your query..."
                }, websocket)
                
                # Process query
                result = await host.process_query(query)
                
                # Send result
                await manager.send_message({
                    "type": "response",
                    "success": result["success"],
                    "data": result
                }, websocket)
            
            elif data.get("type") == "ping":
                await manager.send_message({
                    "type": "pong"
                }, websocket)
    
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        await manager.send_message({
            "type": "error",
            "message": f"Error: {str(e)}"
        }, websocket)
        manager.disconnect(websocket)
