from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

from kavak.ai_agent.graph.tools import get_tools
from kavak.ai_agent.settings import settings

def get_chat_model(temperature: float = 0.7):

    # Get Tools
    tools = get_tools()
    if settings.AGENT_MODELS == "OpenAI":
        return getOpenAIModel(tools, temperature)
    elif settings == "Groq":
        return getGropModel(tools, temperature)

    return None
    
def get_model_for_memory_manager(temperature=0.1, max_retries=2):

    if settings.AGENT_MODELS == "OpenAI":
        return getOpenAISmallModel(temperature, max_retries)
    elif settings == "Groq":
        return getGroqSmallModel(temperature, max_retries)

    return None
    


############ OpenAI Models ############
def getOpenAIModel(tools, temperature: float = 0.7):
    llm = ChatOpenAI(
            api_key= settings.OPENAI_API_KEY,
            model = settings.OPENAI_TEXT_MODEL_NAME, 
            temperature = temperature
    )
    return llm.bind_tools(tools)


def getOpenAISmallModel(temperature=0.1, max_retries=2):
    return ChatOpenAI(
            api_key= settings.OPENAI_API_KEY,
            model = settings.OPENAI_SMALL_TEXT_MODEL_NAME, 
            temperature = temperature
    )


############ Groq Models ############
def getGropModel(tools, temperature: float = 0.7):
    llm = ChatGroq(
        api_key = settings.GROQ_API_KEY,
        model_name = settings.GROQ_TEXT_MODEL_NAME,
        temperature = temperature,
    )
    return llm.bind_tools(tools)


def getGroqSmallModel(temperature=0.1, max_retries=2):
    return ChatGroq(
        api_key = settings.GROQ_API_KEY,
        model_name = settings.GROQ_SMALL_TEXT_MODEL_NAME,
        temperature = temperature,
        max_retries = max_retries
    )