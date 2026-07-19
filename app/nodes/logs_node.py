from app.models.state.incident_state import IncidentState


def search_logs_node(state: IncidentState):

    print("Searching application logs...")

    return {
        "log_results": [
            {
                "level": "ERROR",
                "message": "Database connection timeout"
            }
        ]
    }