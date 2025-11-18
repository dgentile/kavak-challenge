import logging

from functools import lru_cache

from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode

from langfuse.langchain import CallbackHandler

from kavak.ai_agent.graph.state import State
from kavak.ai_agent.graph.tools import get_tools

from kavak.ai_agent.settings import settings

from kavak.ai_agent.graph.nodes import (
    conversation_node,
    memory_extraction_node,
    memory_injection_node,
    summarize_conversation_node
)


class GraphBuilder:

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.tracking = settings.LANGFUSE_TRACKING
        self.langfuse_handler = None
        self.graph = None

    async def compile(self, checkpointer):
        graph_builder = await self._create_workflow_graph()

        if (self.tracking):
            self.langfuse_handler = CallbackHandler()
            return graph_builder.compile(checkpointer=checkpointer).with_config({"callbacks": [self.langfuse_handler]})

        return graph_builder.compile(checkpointer=checkpointer)

    @lru_cache(maxsize=1)
    async def _create_workflow_graph(self):

        # Get Tools
        tools = await get_tools()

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

        graph_builder.add_conditional_edges("conversation_node", self._custom_tools_condition, {
                "tools": "tools",
                "summarize": "summarize_conversation_node",
            })
        graph_builder.add_edge("tools", "conversation_node")

        graph_builder.add_edge("summarize_conversation_node", END)

        return graph_builder


    def _custom_tools_condition(self, state: State):
        self.logger.info("Executing custom_tools_condition")
        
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
