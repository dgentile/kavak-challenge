import logging
from fastapi import FastAPI

from kavak.catalog_rag_tool.catalog_manager import get_catalog_manager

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



app = FastAPI()

@app.post("/ingest_data")
async def ingest_data():
    catalog_manager = get_catalog_manager()
    catalog_manager.ingest_data_from_json_dump("/data/json/data_dump.json")
    return "Done!"