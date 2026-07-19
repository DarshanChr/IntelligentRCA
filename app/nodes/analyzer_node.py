from app.llm import llm
from app.models.state.incident_state import IncidentState


def analyzer_node(state: IncidentState):

    print("Analyzer running...")

    rca = state.get("rca_results", [])
    logs = state.get("log_results", [])
    metrics = state.get("metric_results", [])

    prompt = f"""
    You are an AI production incident investigator.

    Analyze the following evidence.

    Historical RCA:
    {rca}

    Application Logs:
    {logs}

    Application Metrics:
    {metrics}

    Determine the most likely root cause.
    """

    response = llm.invoke(prompt)

    return {
        "root_cause": response.content,
        "confidence_score": 0.85
    }