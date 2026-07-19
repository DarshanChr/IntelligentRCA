from langgraph.prebuilt import ToolNode

from app.llm import tools

tool_node = ToolNode(tools)