"""
MCP Client for Huly Server
Handles communication with the Huly MCP Server using JSON-RPC protocol.
"""
import httpx
from typing import Any, Dict, List, Optional
import json


class HulyMCPClient:
    """Client for interacting with Huly MCP Server."""
    
    def __init__(self, server_url: str):
        """
        Initialize Huly MCP Client.
        
        Args:
            server_url: Base URL of the Huly MCP Server
        """
        self.server_url = server_url.rstrip("/")
        self.client = httpx.AsyncClient(timeout=30.0)
    
    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()
    
    async def discover_tools(self) -> List[Dict[str, Any]]:
        """
        Discover available tools from the Huly MCP Server.
        
        Returns:
            List of tool definitions
        """
        try:
            response = await self.client.post(
                f"{self.server_url}/mcp/tools/list",
                json={}
            )
            response.raise_for_status()
            data = response.json()
            return data.get("tools", [])
        except Exception as e:
            raise Exception(f"Failed to discover Huly tools: {str(e)}")
    
    async def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Any:
        """
        Call a tool on the Huly MCP Server.
        
        Args:
            tool_name: Name of the tool to call
            arguments: Tool arguments
            
        Returns:
            Tool execution result
        """
        try:
            response = await self.client.post(
                f"{self.server_url}/mcp/tools/call",
                json={
                    "name": tool_name,
                    "arguments": arguments
                }
            )
            response.raise_for_status()
            data = response.json()
            
            if data.get("isError", False):
                raise Exception(f"Tool execution error: {data.get('content', [{}])[0].get('text', 'Unknown error')}")
            
            # Parse the JSON response from content
            content = data.get("content", [])
            if content and len(content) > 0:
                text_content = content[0].get("text", "{}")
                return json.loads(text_content)
            
            return None
        except httpx.HTTPError as e:
            raise Exception(f"HTTP error calling Huly tool '{tool_name}': {str(e)}")
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse Huly tool response: {str(e)}")
        except Exception as e:
            raise Exception(f"Failed to call Huly tool '{tool_name}': {str(e)}")
    
    async def get_tasks_for_week(
        self,
        project_name: str,
        from_date: str,
        to_date: str
    ) -> List[Dict[str, Any]]:
        """
        Get tasks for a specific week.
        
        Args:
            project_name: Name of the project
            from_date: Start date (YYYY-MM-DD)
            to_date: End date (YYYY-MM-DD)
            
        Returns:
            List of tasks
        """
        return await self.call_tool(
            "get_tasks_for_week",
            {
                "project_name": project_name,
                "from_date": from_date,
                "to_date": to_date
            }
        )
    
    async def get_tasks_by_assignee(
        self,
        project_name: str,
        assignees: List[str],
        from_date: str,
        to_date: str
    ) -> List[Dict[str, Any]]:
        """
        Get tasks assigned to specific team members.
        
        Args:
            project_name: Name of the project
            assignees: List of assignee names
            from_date: Start date (YYYY-MM-DD)
            to_date: End date (YYYY-MM-DD)
            
        Returns:
            List of tasks
        """
        return await self.call_tool(
            "get_tasks_by_assignee",
            {
                "project_name": project_name,
                "assignees": assignees,
                "from_date": from_date,
                "to_date": to_date
            }
        )
