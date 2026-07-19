from app.llm import llm_with_tools
from app.models.incident_agent_state import IncidentAgentState


def agent_node(state: IncidentAgentState):

    print("Agent reasoning...")

    messages = state["messages"]

    response = llm_with_tools.invoke(messages)

    return {
        "messages": [response],
        "iteration_count":
            state.get("iteration_count", 0) + 1
    }