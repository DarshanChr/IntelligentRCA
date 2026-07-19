from typing import TypedDict, Optional, List, Dict,Any

class IncidentState(TypedDict):
    #user input
    user_query: str

    # planning
    investigation_plan: List[str]

    # Evidence collected from tools
    rca_results: List[Dict[str, Any]]
    log_results: List[Dict[str, Any]]
    metric_results: List[Dict[str, Any]]

    # Analysis
    root_cause: Optional[str]
    confidence_score: Optional[float]

    # control flow
    evidence_sufficient: bool
    interation_count: int

    # Human approval
    approved: Optional[bool]

    # Action
    jira_ticket_id: Optional[str]
    notification_summary: Optional[str]

    # Final response
    final_result: Optional[str]