import asyncio
from langchain_core.tools import tool
import requests

from langchain_community.document_loaders import WebBaseLoader

from langchain_mcp_adapters.client import MultiServerMCPClient

import logging


logger = logging.getLogger(__name__)


async def get_tools():

    return await get_mcp_tools()
    #return [search_brands, search_vehicles, financing_plans_calculator, get_kavak_info]


################ Langchain Tools ################

@tool()
def search_brands(min_price: float = 0, max_price: float = 0, brand: str = ""):
    """
    Tool name: search_brands
    Returns available vehicle's brands in catalog

    Args:
        min_price: Min vehicle price. Optional filter
        max_price: Max vehicle price. Optional filter
        brand: Brand. Optional filter
    """
    logger.info("Calling brands API")

    url = f"http://apiserver:8090/brands?min_price={min_price}&max_price={max_price}&brand={brand}"
    response = requests.get(url)

    # Check the status code
    if response.status_code == 200:
        # Parse the JSON response
        data = response.json()
        logger.info("GET request successful:")
        logger.info(data)
        return data
    else:
        print(f"GET request failed with status code: {response.status_code}")


@tool()
def search_vehicles(min_price: float = 0, max_price: float = 0, brand: str = ""):
    """Returns available vehicle's brands in catalog
    """
    logger.info("Calling vehicles API")

    url = f"http://apiserver:8090/vehicles?min_price={min_price}&max_price={max_price}&brand={brand}"
    response = requests.get(url)

    # Check the status code
    if response.status_code == 200:
        # Parse the JSON response
        data = response.json()
        logger.info("GET request successful:")
        logger.info(data)
        return data
    else:
        print(f"GET request failed with status code: {response.status_code}")


@tool()
def financing_plans_calculator(vehicle_price: float = 0):
    """
    Tool name: financing_plans_calculator
    Provide financial plan options based on vehicle price

    Args:
        vehicle_price: Vehicle price. Optional
    """
    logger.info("Calling Financing API")

    url = f"http://apiserver:8090/financing_plans?vehicle_price={vehicle_price}"
    response = requests.get(url)

    # Check the status code
    if response.status_code == 200:
        # Parse the JSON response
        data = response.json()
        logger.info("GET request successful:")
        logger.info(data)
        return data
    else:
        print(f"GET request failed with status code: {response.status_code}")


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
