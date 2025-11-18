from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

from kavak.ai_agent.graph.tools import get_tools
from kavak.ai_agent.settings import settings

async def get_chat_model(temperature: float = 0.7):

    # Get Tools
    tools = await get_tools()
    if settings.AGENT_MODELS == "OpenAI":
        return await _getOpenAIModel(tools, temperature)
    elif settings == "Groq":
        return await _getGropModel(tools, temperature)

    return None
    
async def get_model_for_memory_manager(temperature=0.1, max_retries=2):

    if settings.AGENT_MODELS == "OpenAI":
        return await _getOpenAISmallModel(temperature, max_retries)
    elif settings == "Groq":
        return await _getGroqSmallModel(temperature, max_retries)

    return None
    


############ OpenAI Models ############
async def _getOpenAIModel(tools, temperature: float = 0.7):
    llm = ChatOpenAI(
            api_key= settings.OPENAI_API_KEY,
            model = settings.OPENAI_TEXT_MODEL_NAME, 
            temperature = temperature
    )
    return llm.bind_tools(tools)


async def _getOpenAISmallModel(temperature=0.1, max_retries=2):
    return ChatOpenAI(
            api_key= settings.OPENAI_API_KEY,
            model = settings.OPENAI_SMALL_TEXT_MODEL_NAME, 
            temperature = temperature
    )


############ Groq Models ############
async def _getGropModel(tools, temperature: float = 0.7):
    llm = ChatGroq(
        api_key = settings.GROQ_API_KEY,
        model_name = settings.GROQ_TEXT_MODEL_NAME,
        temperature = temperature,
    )
    return llm.bind_tools(tools)


async def _getGroqSmallModel(temperature=0.1, max_retries=2):
    return ChatGroq(
        api_key = settings.GROQ_API_KEY,
        model_name = settings.GROQ_SMALL_TEXT_MODEL_NAME,
        temperature = temperature,
        max_retries = max_retries
    )