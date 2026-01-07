"""
MCP Host
Orchestrates multiple MCP clients and manages AI interactions.
"""
from typing import Any, Dict, List, Optional
from datetime import datetime, timedelta
import re
from anthropic import Anthropic

from .clients.huly_client import HulyMCPClient
from .clients.analytics_client import AnalyticsMCPClient
from config.settings import get_settings


class MCPHost:
    """
    MCP Host Application.
    Orchestrates MCP clients and manages Claude API interactions.
    """
    
    def __init__(self):
        """Initialize MCP Host with clients and AI."""
        self.settings = get_settings()
        
        # Initialize MCP clients
        self.huly_client = HulyMCPClient(self.settings.huly_mcp_server_url)
        self.analytics_client = AnalyticsMCPClient(self.settings.analytics_mcp_server_url)
        
        # Initialize Claude API
        self.claude = Anthropic(api_key=self.settings.anthropic_api_key)
    
    async def close(self):
        """Close all client connections."""
        await self.huly_client.close()
        await self.analytics_client.close()
    
    async def discover_all_tools(self) -> Dict[str, List[Dict[str, Any]]]:
        """
        Discover tools from all MCP servers.
        
        Returns:
            Dictionary mapping server names to their tools
        """
        huly_tools = await self.huly_client.discover_tools()
        analytics_tools = await self.analytics_client.discover_tools()
        
        return {
            "huly": huly_tools,
            "analytics": analytics_tools
        }
    
    def parse_intent(self, query: str) -> Dict[str, Any]:
        """
        Parse user query to extract intent and entities.
        Uses simple pattern matching - in production, use Claude for better NLU.
        
        Args:
            query: User's natural language query
            
        Returns:
            Dictionary with intent and extracted entities
        """
        query_lower = query.lower()
        
        # Determine query type
        if "evaluate" in query_lower and ("member" in query_lower or "team" in query_lower):
            query_type = "member_evaluation"
        elif "week" in query_lower or "this week" in query_lower:
            query_type = "weekly_analytics"
        elif "month" in query_lower:
            query_type = "monthly_analytics"
        else:
            query_type = "general"
        
        # Extract project name
        project_match = re.search(r'(?:project|on)\s+([A-Za-z0-9_-]+)', query, re.IGNORECASE)
        project_name = project_match.group(1) if project_match else "DefaultProject"
        
        # Extract team member names
        members = []
        member_pattern = r'team_member\d+|[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*'
        member_matches = re.findall(member_pattern, query)
        if member_matches:
            members = member_matches
        
        # Calculate date ranges
        today = datetime.now()
        
        if "this week" in query_lower or "week" in query_lower:
            # Get current week (Monday to Sunday)
            start_of_week = today - timedelta(days=today.weekday())
            end_of_week = start_of_week + timedelta(days=6)
            from_date = start_of_week.strftime("%Y-%m-%d")
            to_date = end_of_week.strftime("%Y-%m-%d")
        elif "month" in query_lower:
            # Get current month
            start_of_month = today.replace(day=1)
            if today.month == 12:
                end_of_month = today.replace(year=today.year + 1, month=1, day=1) - timedelta(days=1)
            else:
                end_of_month = today.replace(month=today.month + 1, day=1) - timedelta(days=1)
            from_date = start_of_month.strftime("%Y-%m-%d")
            to_date = end_of_month.strftime("%Y-%m-%d")
        else:
            # Default to last 7 days
            from_date = (today - timedelta(days=7)).strftime("%Y-%m-%d")
            to_date = today.strftime("%Y-%m-%d")
        
        return {
            "query_type": query_type,
            "project_name": project_name,
            "members": members,
            "from_date": from_date,
            "to_date": to_date,
            "original_query": query
        }
    
    async def handle_weekly_analytics(self, intent: Dict[str, Any]) -> Dict[str, Any]:
        """
        Handle weekly analytics query.
        
        Args:
            intent: Parsed intent with entities
            
        Returns:
            Analytics results with narrative
        """
        # Step 1: Fetch tasks from Huly MCP Server
        tasks = await self.huly_client.get_tasks_for_week(
            project_name=intent["project_name"],
            from_date=intent["from_date"],
            to_date=intent["to_date"]
        )
        
        # Step 2: Analyze tasks using Analytics MCP Server
        analytics = await self.analytics_client.analyze_weekly_team_tasks(
            raw_task_list=tasks
        )
        
        # Step 3: Generate natural language response using Claude
        narrative = await self.generate_narrative(
            query=intent["original_query"],
            data=analytics,
            context_type="weekly_analytics"
        )
        
        return {
            "type": "weekly_analytics",
            "analytics": analytics,
            "narrative": narrative,
            "raw_tasks": tasks
        }
    
    async def handle_member_evaluation(self, intent: Dict[str, Any]) -> Dict[str, Any]:
        """
        Handle team member evaluation query.
        
        Args:
            intent: Parsed intent with entities
            
        Returns:
            Evaluation results with narrative
        """
        # Step 1: Fetch tasks for specified members from Huly MCP Server
        if intent["members"]:
            tasks = await self.huly_client.get_tasks_by_assignee(
                project_name=intent["project_name"],
                assignees=intent["members"],
                from_date=intent["from_date"],
                to_date=intent["to_date"]
            )
        else:
            # If no members specified, get all tasks
            tasks = await self.huly_client.get_tasks_for_week(
                project_name=intent["project_name"],
                from_date=intent["from_date"],
                to_date=intent["to_date"]
            )
        
        # Step 2: Evaluate using Analytics MCP Server
        evaluation = await self.analytics_client.evaluate_monthly_progress(
            member_task_stats=tasks
        )
        
        # Step 3: Generate natural language response using Claude
        narrative = await self.generate_narrative(
            query=intent["original_query"],
            data=evaluation,
            context_type="member_evaluation"
        )
        
        return {
            "type": "member_evaluation",
            "evaluation": evaluation,
            "narrative": narrative,
            "raw_tasks": tasks
        }
    
    async def generate_narrative(
        self,
        query: str,
        data: Dict[str, Any],
        context_type: str
    ) -> str:
        """
        Generate natural language narrative using Claude.
        
        Args:
            query: Original user query
            data: Analytics or evaluation data
            context_type: Type of context (weekly_analytics or member_evaluation)
            
        Returns:
            Natural language narrative
        """
        if context_type == "weekly_analytics":
            prompt = f"""Based on the following weekly analytics data, provide a clear and concise summary answering the user's question.

User Question: {query}

Analytics Data:
{data}

Please provide:
1. A direct answer to the question
2. Key highlights and insights
3. Any notable trends or concerns

Keep the response conversational and easy to understand."""
        
        elif context_type == "member_evaluation":
            prompt = f"""Based on the following team member evaluation data, provide a comprehensive performance analysis.

User Question: {query}

Evaluation Data:
{data}

Please provide:
1. Individual performance summaries
2. Comparative analysis
3. Strengths and areas for improvement
4. Actionable recommendations

Keep the response professional yet conversational."""
        
        else:
            prompt = f"Answer the following question based on this data:\n\nQuestion: {query}\n\nData: {data}"
        
        try:
            message = self.claude.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1024,
                messages=[{
                    "role": "user",
                    "content": prompt
                }]
            )
            
            return message.content[0].text
        except Exception as e:
            return f"Generated summary based on data (Claude API unavailable: {str(e)})"
    
    async def process_query(self, query: str) -> Dict[str, Any]:
        """
        Process a user query end-to-end.
        
        Args:
            query: User's natural language query
            
        Returns:
            Complete response with analytics/evaluation and narrative
        """
        try:
            # Parse intent
            intent = self.parse_intent(query)
            
            # Route to appropriate handler
            if intent["query_type"] == "weekly_analytics":
                result = await self.handle_weekly_analytics(intent)
            elif intent["query_type"] in ["member_evaluation", "monthly_analytics"]:
                result = await self.handle_member_evaluation(intent)
            else:
                # Generic query - try weekly analytics as default
                result = await self.handle_weekly_analytics(intent)
            
            return {
                "success": True,
                "intent": intent,
                "result": result
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to process query: {str(e)}"
            }
