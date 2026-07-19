from langchain_ollama import ChatOllama

from app.models.incident_agent_state import IncidentAgentState
from app.models.investigation_plan import InvestigationPlan
from app.nodes.tools import search_historical_rca, search_application_logs, fetch_application_metrics

llm = ChatOllama(
    #model="qwen3:8b"
    model ="llama3.2:3b",
    temperature=0
)

planner_llm = llm.with_structured_output(
    InvestigationPlan
)

tools = [
    search_historical_rca,
    search_application_logs,
    fetch_application_metrics
]

llm_with_tools = llm.bind_tools(tools)

def should_continue(state: IncidentAgentState):

    last_message = state["messages"][-1]

    if state.get("iteration_count", 0) >= 5:
        return "end"

    if last_message.tool_calls:
        return "tools"

    return "end"