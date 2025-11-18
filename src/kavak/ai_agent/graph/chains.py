from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from kavak.ai_agent.core.prompts import SYSTEM_PROMPT
from kavak.ai_agent.models.models import get_chat_model


async def get_character_response_chain(summary: str = ""):
    model = await get_chat_model()
    system_message = SYSTEM_PROMPT

    if summary:
        system_message += f"\n\nSummary of conversation earlier between the agent and the user: {summary}"

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_message),
            MessagesPlaceholder(variable_name="messages"),
        ]
    )

    return prompt | model
