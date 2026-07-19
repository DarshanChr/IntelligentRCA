from app.models.state.incident_state import IncidentState


def route_tools(state: IncidentState):

    tools = state["investigation_plan"]

    routes = []

    if "rca" in tools:
        routes.append("search_rca")

    if "logs" in tools:
        routes.append("search_logs")

    if "metrics" in tools:
        routes.append("search_metrics")

    if not routes:
        routes.append("analyzer")

    return routes