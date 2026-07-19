from langgraph.graph import StateGraph, START, END

from app.llm import should_continue
from app.models.incident_agent_state import IncidentAgentState
from app.models.rca_suggestion import RCASuggestionRequest
from app.nodes.agent_node import agent_node
from app.nodes.tool_node import tool_node

builder = StateGraph(IncidentAgentState)


builder.add_node(
    "agent",
    agent_node
)


builder.add_node(
    "tools",
    tool_node
)


builder.add_edge(
    START,
    "agent"
)


builder.add_conditional_edges(
    "agent",
    should_continue,
    {
        "tools": "tools",
        "end": END
    }
)


builder.add_edge(
    "tools",
    "agent"
)


graph = builder.compile()

from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)


system_prompt = """
You are an AI production incident investigator.

Your job is to investigate production incidents
and determine the most likely root cause.

You have access to:

- Historical RCA search
- Application logs
- Application metrics

Use tools whenever you need evidence.

Do not guess the root cause without sufficient evidence.

Once you have enough evidence, provide:

1. Root cause
2. Supporting evidence
3. Recommended resolution
4. Confidence level
"""


#result = graph.invoke({
#    "messages": [
#        SystemMessage(content=system_prompt),

 #       HumanMessage(
  #          content=
   #         "Payment API is returning HTTP 500 errors "
    #        "and response latency has increased."
     #   )
    #],

    #"iteration_count": 0
#})