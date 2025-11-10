import logging

from functools import lru_cache
from typing_extensions import Literal

from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode

from kavak.ai_agent.graph.state import State
from kavak.ai_agent.graph.tools import get_tools

from kavak.ai_agent.settings import settings

logger = logging.getLogger(__name__)

from kavak.ai_agent.graph.nodes import (
    conversation_node,
    memory_extraction_node,
    memory_injection_node,
    summarize_conversation_node
)


@lru_cache(maxsize=1)
def create_workflow_graph():

    # Get Tools
    tools = get_tools()

    graph_builder = StateGraph(State)

    # Add all nodes
    graph_builder.add_node("memory_extraction_node", memory_extraction_node)
    graph_builder.add_node("memory_injection_node", memory_injection_node)
    graph_builder.add_node("conversation_node", conversation_node)
    graph_builder.add_node("tools", ToolNode(tools))
    graph_builder.add_node("summarize_conversation_node", summarize_conversation_node)

    # Flow
    graph_builder.add_edge(START, "memory_extraction_node")

    graph_builder.add_edge("memory_extraction_node", "memory_injection_node")
    graph_builder.add_edge("memory_injection_node", "conversation_node")
    #graph_builder.add_conditional_edges("conversation_node", tools_condition)

    graph_builder.add_conditional_edges("conversation_node", custom_tools_condition, {
            "tools": "tools",
            "summarize": "summarize_conversation_node",
        })
    graph_builder.add_edge("tools", "conversation_node")

    graph_builder.add_edge("summarize_conversation_node", END)

    return graph_builder


def custom_tools_condition(state: State):
    logger.info("Executing custom_tools_condition")
    
    if isinstance(state, list):
        ai_message = state[-1]
    elif (isinstance(state, dict) and (messages := state.get("messages", []))) or (
        messages := getattr(state, "messages", [])
    ):
        ai_message = messages[-1]
    else:
        msg = f"No messages found in input state to tool_edge: {state}"
        raise ValueError(msg)
    
    if hasattr(ai_message, "tool_calls") and len(ai_message.tool_calls) > 0:
        return "tools"
   
    return "summarize"
