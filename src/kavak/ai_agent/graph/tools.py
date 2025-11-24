import logging
from pydantic import BaseModel

from langchain_core.tools import tool
from langchain_community.document_loaders import WebBaseLoader
from langchain_mcp_adapters.client import MultiServerMCPClient

from kavak.catalog_rag_tool.catalog_manager import get_catalog_manager
from kavak.ai_agent.settings import settings


logger = logging.getLogger(__name__)
catalog_manager = get_catalog_manager()


async def get_tools():
    mcp_tools = await get_mcp_tools()   
    return mcp_tools + [catalog_retriever, get_kavak_info]


# ################ Langchain Tools ################

# ##### Catalog RAG Tool #####
class RagToolSchema(BaseModel):
    query: str 

@tool(args_schema=RagToolSchema, response_format="content_and_artifact")
def catalog_retriever(query: str):
    """Retrieve information to help answer a question.

        Args
        - query: question in English
    """
    logger.info(f"Calling catalog_retriever with: {query}")    
    retriever = catalog_manager.as_retriever(
        search_type="similarity_score_threshold",
        search_kwargs={
            "score_threshold": settings.VCATALOG_SIMILARITY_SCORE_THRESHOLD, 
            "k": settings.VCATALOG_RESULTS_TOP_K
        },
    )
    retrieved_docs = retriever.invoke(query)
    serialized = "\n\n".join(
        (f"Source: {doc.metadata}\nContent: {doc.page_content}")
        for doc in retrieved_docs
    )

    for d in retrieved_docs:
        logger.info(d)
    return serialized, retrieved_docs


@tool()
def get_kavak_info():
    """Returns information about Kavak's value proposition
    """

    logger.info("Getting info about Kavak...")
    loader = WebBaseLoader("https://www.kavak.com/mx/blog/sedes-de-kavak-en-mexico")
    return loader.load()


################ MCP Tools ################
async def get_mcp_tools():    
    
    client = MultiServerMCPClient(  
            {
                "kavak": {
                    "transport": "streamable_http",
                    "url": "http://mcpserver:8091/mcp",
                } 
            }
        )
    return await client.get_tools()


################################
