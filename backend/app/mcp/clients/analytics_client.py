"""
MCP Client for Analytics Server
Handles communication with the Analytics MCP Server using JSON-RPC protocol.
"""
import httpx
from typing import Any, Dict, List
import json


class AnalyticsMCPClient:
    """Client for interacting with Analytics MCP Server."""
    
    def __init__(self, server_url: str):
        """
        Initialize Analytics MCP Client.
        
        Args:
            server_url: Base URL of the Analytics MCP Server
        """
        self.server_url = server_url.rstrip("/")
        self.client = httpx.AsyncClient(timeout=30.0)
    
    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()
    
    async def discover_tools(self) -> List[Dict[str, Any]]:
        """
        Discover available tools from the Analytics MCP Server.
        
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
            raise Exception(f"Failed to discover Analytics tools: {str(e)}")
    
    async def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Any:
        """
        Call a tool on the Analytics MCP Server.
        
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
            raise Exception(f"HTTP error calling Analytics tool '{tool_name}': {str(e)}")
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse Analytics tool response: {str(e)}")
        except Exception as e:
            raise Exception(f"Failed to call Analytics tool '{tool_name}': {str(e)}")
    
    async def analyze_weekly_team_tasks(
        self,
        raw_task_list: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Analyze weekly team tasks.
        
        Args:
            raw_task_list: List of task objects to analyze
            
        Returns:
            Analytics results
        """
        return await self.call_tool(
            "analyze_weekly_team_tasks",
            {"raw_task_list": raw_task_list}
        )
    
    async def evaluate_monthly_progress(
        self,
        member_task_stats: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Evaluate monthly progress of team members.
        
        Args:
            member_task_stats: List of tasks grouped by member
            
        Returns:
            Evaluation results
        """
        return await self.call_tool(
            "evaluate_monthly_progress",
            {"member_task_stats": member_task_stats}
        )
