import logging
import chainlit as cl
from langchain_core.messages import AIMessageChunk, HumanMessage
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

from kavak.ai_agent.graph.graph import GraphBuilder
from kavak.ai_agent.settings import settings

# Configure the root logger to output to the console
logging.basicConfig(level=logging.INFO, # Set the minimum logging level to display
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')


@cl.on_chat_start
async def on_chat_start():
    """Initialize the chat session"""
    # thread_id = cl.user_session.get("id")
    cl.user_session.set("thread_id", 1)


@cl.on_message
async def on_message(message: cl.Message):
    """Handle text messages"""
    msg = cl.Message(content="")

    content = message.content

    # Process through graph with enriched message content
    thread_id = cl.user_session.get("thread_id")

    async with cl.Step(type="run"):
        async with AsyncSqliteSaver.from_conn_string(settings.SHORT_TERM_MEMORY_DB_PATH) as short_term_memory:
            #graph = await graph_builder.compile(checkpointer=short_term_memory)
            graph_builder = GraphBuilder()
            graph = await graph_builder.compile(checkpointer=short_term_memory)

            async for chunk in graph.astream(
                {"messages": [HumanMessage(content=content)]},
                {"configurable": {"thread_id": thread_id}},
                stream_mode="messages",
            ):
                if chunk[1]["langgraph_node"] == "conversation_node" and isinstance(chunk[0], AIMessageChunk):
                    await msg.stream_token(chunk[0].content)

            await graph.aget_state(config={"configurable": {"thread_id": thread_id}})

    await msg.send()