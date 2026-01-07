"""
Analytics MCP Server
Implements MCP protocol to process task data and compute analytics.
This server does NOT fetch data - it only processes data provided to it.
"""
import json
from typing import Any, Dict, List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from collections import defaultdict
from datetime import datetime

app = FastAPI(title="Analytics MCP Server", version="1.0.0")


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


# Analytics Models
class WeeklyAnalytics(BaseModel):
    """Weekly team analytics result."""
    total_tasks: int
    completed_tasks: int
    in_progress_tasks: int
    total_bugs: int
    total_features: int
    critical_bugs_total: int
    critical_bugs_completed: int
    critical_bugs_pending: int
    completion_rate: float
    bug_to_feature_ratio: float
    task_breakdown: Dict[str, int]


class MemberEvaluation(BaseModel):
    """Individual team member evaluation."""
    member_name: str
    total_tasks: int
    completed_tasks: int
    bugs_fixed: int
    features_delivered: int
    critical_bugs_handled: int
    completion_rate: float
    bug_to_feature_ratio: float
    average_completion_time_days: float
    consistency_score: float  # 0-100


class ComparativeEvaluation(BaseModel):
    """Comparative evaluation of multiple team members."""
    evaluations: List[MemberEvaluation]
    top_performer: str
    insights: List[str]


# MCP Tool Definitions
TOOLS = [
    ToolDefinition(
        name="analyze_weekly_team_tasks",
        description="Analyze a list of tasks to compute weekly team metrics",
        inputSchema={
            "type": "object",
            "properties": {
                "raw_task_list": {
                    "type": "array",
                    "description": "List of task objects to analyze",
                    "items": {"type": "object"}
                }
            },
            "required": ["raw_task_list"]
        }
    ),
    ToolDefinition(
        name="evaluate_monthly_progress",
        description="Evaluate and compare team members based on their task statistics",
        inputSchema={
            "type": "object",
            "properties": {
                "member_task_stats": {
                    "type": "array",
                    "description": "List of tasks grouped by team member",
                    "items": {"type": "object"}
                }
            },
            "required": ["member_task_stats"]
        }
    )
]


# Analytics Logic
def analyze_weekly_tasks(tasks: List[Dict[str, Any]]) -> WeeklyAnalytics:
    """
    Analyze weekly task data and compute metrics.
    """
    total_tasks = len(tasks)
    completed_tasks = sum(1 for t in tasks if t.get("status") == "completed")
    in_progress_tasks = sum(1 for t in tasks if t.get("status") == "in_progress")
    
    bugs = [t for t in tasks if t.get("task_type") == "bug"]
    features = [t for t in tasks if t.get("task_type") == "feature"]
    
    total_bugs = len(bugs)
    total_features = len(features)
    
    critical_bugs = [b for b in bugs if b.get("is_critical", False)]
    critical_bugs_total = len(critical_bugs)
    critical_bugs_completed = sum(1 for b in critical_bugs if b.get("status") == "completed")
    critical_bugs_pending = critical_bugs_total - critical_bugs_completed
    
    completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    bug_to_feature_ratio = (total_bugs / total_features) if total_features > 0 else total_bugs
    
    # Task breakdown by status
    task_breakdown = defaultdict(int)
    for task in tasks:
        status = task.get("status", "unknown")
        task_breakdown[status] += 1
    
    return WeeklyAnalytics(
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        in_progress_tasks=in_progress_tasks,
        total_bugs=total_bugs,
        total_features=total_features,
        critical_bugs_total=critical_bugs_total,
        critical_bugs_completed=critical_bugs_completed,
        critical_bugs_pending=critical_bugs_pending,
        completion_rate=round(completion_rate, 2),
        bug_to_feature_ratio=round(bug_to_feature_ratio, 2),
        task_breakdown=dict(task_breakdown)
    )


def evaluate_member_performance(member_name: str, tasks: List[Dict[str, Any]]) -> MemberEvaluation:
    """
    Evaluate individual team member performance.
    """
    total_tasks = len(tasks)
    completed_tasks = sum(1 for t in tasks if t.get("status") == "completed")
    
    bugs_fixed = sum(1 for t in tasks if t.get("task_type") == "bug" and t.get("status") == "completed")
    features_delivered = sum(1 for t in tasks if t.get("task_type") == "feature" and t.get("status") == "completed")
    critical_bugs_handled = sum(1 for t in tasks if t.get("is_critical", False) and t.get("task_type") == "bug")
    
    completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    bug_to_feature_ratio = (bugs_fixed / features_delivered) if features_delivered > 0 else bugs_fixed
    
    # Calculate average completion time
    completed_with_dates = [
        t for t in tasks 
        if t.get("status") == "completed" and t.get("created_date") and t.get("completed_date")
    ]
    
    if completed_with_dates:
        total_days = 0
        for task in completed_with_dates:
            try:
                created = datetime.fromisoformat(task["created_date"])
                completed = datetime.fromisoformat(task["completed_date"])
                total_days += (completed - created).days
            except:
                pass
        avg_completion_time = total_days / len(completed_with_dates) if completed_with_dates else 0
    else:
        avg_completion_time = 0
    
    # Consistency score (based on completion rate and critical bug handling)
    consistency_score = (
        completion_rate * 0.6 +  # 60% weight on completion rate
        (critical_bugs_handled / total_tasks * 100 if total_tasks > 0 else 0) * 0.4  # 40% on critical bugs
    )
    
    return MemberEvaluation(
        member_name=member_name,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        bugs_fixed=bugs_fixed,
        features_delivered=features_delivered,
        critical_bugs_handled=critical_bugs_handled,
        completion_rate=round(completion_rate, 2),
        bug_to_feature_ratio=round(bug_to_feature_ratio, 2),
        average_completion_time_days=round(avg_completion_time, 2),
        consistency_score=round(consistency_score, 2)
    )


def compare_team_members(member_tasks: Dict[str, List[Dict[str, Any]]]) -> ComparativeEvaluation:
    """
    Compare multiple team members and generate insights.
    """
    evaluations = []
    
    for member_name, tasks in member_tasks.items():
        evaluation = evaluate_member_performance(member_name, tasks)
        evaluations.append(evaluation)
    
    # Determine top performer based on consistency score
    top_performer = max(evaluations, key=lambda e: e.consistency_score).member_name if evaluations else "N/A"
    
    # Generate insights
    insights = []
    
    if len(evaluations) >= 2:
        # Compare completion rates
        avg_completion = sum(e.completion_rate for e in evaluations) / len(evaluations)
        high_performers = [e.member_name for e in evaluations if e.completion_rate > avg_completion]
        if high_performers:
            insights.append(f"{', '.join(high_performers)} exceeded average completion rate of {avg_completion:.1f}%")
        
        # Critical bug handling
        critical_handlers = [e for e in evaluations if e.critical_bugs_handled > 0]
        if critical_handlers:
            best_critical = max(critical_handlers, key=lambda e: e.critical_bugs_handled)
            insights.append(f"{best_critical.member_name} handled the most critical bugs ({best_critical.critical_bugs_handled})")
        
        # Feature delivery
        feature_leaders = [e for e in evaluations if e.features_delivered > 0]
        if feature_leaders:
            best_features = max(feature_leaders, key=lambda e: e.features_delivered)
            insights.append(f"{best_features.member_name} delivered the most features ({best_features.features_delivered})")
    
    return ComparativeEvaluation(
        evaluations=evaluations,
        top_performer=top_performer,
        insights=insights
    )


# Tool Handlers
async def handle_analyze_weekly_team_tasks(arguments: Dict[str, Any]) -> Dict[str, Any]:
    """Handle analyze_weekly_team_tasks tool call."""
    raw_task_list = arguments["raw_task_list"]
    analytics = analyze_weekly_tasks(raw_task_list)
    return analytics.model_dump()


async def handle_evaluate_monthly_progress(arguments: Dict[str, Any]) -> Dict[str, Any]:
    """Handle evaluate_monthly_progress tool call."""
    member_task_stats = arguments["member_task_stats"]
    
    # Group tasks by member
    member_tasks = defaultdict(list)
    for item in member_task_stats:
        if isinstance(item, dict) and "assignee" in item:
            assignee = item["assignee"]
            if assignee:
                member_tasks[assignee].append(item)
    
    evaluation = compare_team_members(dict(member_tasks))
    return evaluation.model_dump()


# MCP Protocol Endpoints
@app.post("/mcp/tools/list", response_model=ToolListResponse)
async def list_tools():
    """
    MCP Protocol: List available tools.
    Returns all analytics tools this server provides.
    """
    return ToolListResponse(tools=TOOLS)


@app.post("/mcp/tools/call", response_model=ToolCallResponse)
async def call_tool(request: ToolCallRequest):
    """
    MCP Protocol: Execute an analytics tool.
    Routes the call to the appropriate analytics handler.
    """
    try:
        if request.name == "analyze_weekly_team_tasks":
            result = await handle_analyze_weekly_team_tasks(request.arguments)
        elif request.name == "evaluate_monthly_progress":
            result = await handle_evaluate_monthly_progress(request.arguments)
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
                "text": f"Error executing analytics: {str(e)}"
            }],
            isError=True
        )


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "server": "Analytics MCP Server",
        "version": "1.0.0"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
