from typing import Annotated, TypedDict

from langgraph.graph.message import add_messages


class IncidentAgentState(TypedDict):

    messages: Annotated[list, add_messages]

    iteration_count: int