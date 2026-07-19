from app.models.state.incident_state import IncidentState


def search_rca_node(state: IncidentState):

    print("Searching historical RCA...")

    return {
        "rca_results": [
            {
                "incident": "Payment API 500 error",
                "root_cause": "Database connection pool exhausted"
            }
        ]
    }