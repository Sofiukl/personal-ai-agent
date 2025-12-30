from langgraph.graph import StateGraph, START, END
from nodes.assistant import assistant_node
from nodes.tools import is_tool_call, tool_node
from state import PersonalAgentState

graph = StateGraph(PersonalAgentState)
graph.add_node("assistant", assistant_node)
graph.add_node("tools", tool_node)


graph.add_edge(START, "assistant")
graph.add_conditional_edges("assistant", is_tool_call, {
    True: "tools",
    False: END
})
graph.add_edge("tools", "assistant")

