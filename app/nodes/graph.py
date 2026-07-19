from langgraph.graph import StateGraph, START, END

from app.models.state.incident_state import IncidentState
from app.nodes.route_tools import route_tools
from app.nodes.analyzer_node import analyzer_node
from app.nodes.logs_node import search_logs_node
from app.nodes.metrics_node import search_metrics_node
from app.nodes.panner_node import planner_node
from app.nodes.rca_node import search_rca_node

builder = StateGraph(IncidentState)

builder.add_node(
    "planner",
    planner_node
)

builder.add_node(
    "search_rca",
    search_rca_node
)

builder.add_node(
    "search_logs",
    search_logs_node
)

builder.add_node(
    "search_metrics",
    search_metrics_node
)

builder.add_node(
    "analyzer",
    analyzer_node
)


builder.add_edge(
    START,
    "planner"
)


builder.add_conditional_edges(
    "planner",
    route_tools,
    {
        "search_rca": "search_rca",
        "search_logs": "search_logs",
        "search_metrics": "search_metrics",
        "analyzer": "analyzer"
    }
)


builder.add_edge(
    "search_rca",
    "analyzer"
)

builder.add_edge(
    "search_logs",
    "analyzer"
)

builder.add_edge(
    "search_metrics",
    "analyzer"
)


builder.add_edge(
    "analyzer",
    END
)


graph = builder.compile()

result = graph.invoke({
    "user_query":
        "Payment API is returning HTTP 500 errors "
        "and latency has increased.",

    "investigation_plan": [],
    "plan_reasoning": None,

    "rca_results": [],
    "log_results": [],
    "metric_results": [],

    "root_cause": None,
    "confidence_score": None
})


print(result["root_cause"])