from app.models.state.incident_state import IncidentState


def search_metrics_node(state: IncidentState):

    print("Fetching metrics...")

    return {
        "metric_results": [
            {
                "metric": "db_connection_pool_usage",
                "value": 98
            }
        ]
    }