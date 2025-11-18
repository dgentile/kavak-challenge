import logging
import os

from fastapi import APIRouter, Request, Response, Form

from langchain_core.messages import HumanMessage
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

from kavak.ai_agent.graph.graph import GraphBuilder
from kavak.ai_agent.settings import settings

from twilio.rest import Client

# Configure logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Create console handler and set level to debug
ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)

# Create formatter
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# Add formatter to ch
ch.setFormatter(formatter)

# Add ch to logger
logger.addHandler(ch)


# Router for WhatsApp respo
whatsapp_router = APIRouter()


TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")


@whatsapp_router.api_route("/whatsapp_endpoint", methods=["GET", "POST"])
async def whatsapp_handler(request: Request, From: str = Form(...), Body: str = Form(...)):
    logger.info(f'WhatsApp endpoint triggered...')
    logger.info(f'Request: {request}')
    logger.info(f'Body: {Body}')
    logger.info(f'From: {From}')

    message = Body
    from_number = From.replace('whatsapp:+', '')
    session_id = from_number

    content = message
    # Process message through the graph agent
    async with AsyncSqliteSaver.from_conn_string(settings.SHORT_TERM_MEMORY_DB_PATH) as short_term_memory:
        #graph = await graph_builder.compile(checkpointer=short_term_memory)
        graph_builder = GraphBuilder()
        graph = await graph_builder.compile(checkpointer=short_term_memory)

        await graph.ainvoke(
            {"messages": [HumanMessage(content=content)]},
            {"configurable": {"thread_id": session_id}},
        )

        # Get the workflow type and response from the state
        output_state = await graph.aget_state(config={"configurable": {"thread_id": session_id}})
    
    response_message = output_state.values["messages"][-1].content
    
    logger.info(f"Response to {from_number} -> {response_message}")
    #await send_response(From, response_message)
    return Response(content=f"Response: {response_message}", status_code=200)


async def send_response(to_number, message) -> None:
    """ Send a message via Twilio WhatsApp """
    
    from_whatsapp_number = "whatsapp:" + TWILIO_WHATSAPP_NUMBER
    
    twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    twilio_client.messages.create(body=message,
                                  from_=from_whatsapp_number,
                                  to=to_number)