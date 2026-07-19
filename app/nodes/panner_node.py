from langgraph.graph import StateGraph, START, END

from app.llm import planner_llm
from app.models.state.incident_state import IncidentState


def planner_node(state: IncidentState):

    print("Planner Agent Running...")

    query = state["user_query"]

    prompt = f"""
    You are an AI production incident investigator.

    Analyze the following incident:

    {query}

    Available investigation tools:

    rca:
    Search historical incidents and root cause reports.

    logs:
    Search application logs for errors and exceptions.

    metrics:
    Check application metrics such as CPU, memory,
    latency and request rate.

    Decide which tools are required to investigate
    this incident.

    Only select tools that are relevant.
    """

    plan = planner_llm.invoke(prompt)

    return {
        "investigation_plan": plan.tools_needed,
        "plan_reasoning": plan.reasoning
    }


def analyzer_node(state: IncidentState):
    print("Analyzer Agent Running...")

    return {
        "root_cause": "Root cause analysis will be implemented later.",
        "confidence_score": 0.0
    }


