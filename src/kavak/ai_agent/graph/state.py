from langgraph.graph import MessagesState

class State(MessagesState):
    """State class for the AI Agent workflow

        Attributes:
        last_message (AnyMessage): The most recent message in the conversation, can be any valid
            LangChain message type (HumanMessage, AIMessage, etc.)
        memory_context (str): The context of the memories to be injected into the character card.
    """

    summary: str
    memory_context: str
