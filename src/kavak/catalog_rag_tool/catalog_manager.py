import logging
import json
import re
from flatten_json import flatten
from functools import lru_cache
from typing import List, Optional, Any

from langchain_core.documents import Document
from langchain_community.document_loaders import JSONLoader
from langchain_openai import OpenAIEmbeddings

from langchain_qdrant import QdrantVectorStore

from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams

from kavak.catalog_rag_tool.settings import settings

class CatalogManager:
    _instance: Optional["CatalogManager"] = None
    _initialized: bool = False

    def __new__(cls) -> "CatalogManager":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not self._initialized:
            self.logger = logging.getLogger(__name__)
            self.collection_name = settings.COLLECTION_NAME
            self.vector_dimension = settings.VECTOR_DIMENSION
            self.max_chunk_size = settings.MAX_CHUNK_SIZE
            self.vector_store_client = QdrantClient(url=settings.QDRANT_URL, api_key=settings.QDRANT_API_KEY)
            self._create_collection()
            self.embedding = OpenAIEmbeddings(openai_api_key=settings.OPENAI_API_KEY)            
            self.vector_store = QdrantVectorStore(
                client = self.vector_store_client,
                collection_name = self.collection_name, 
                embedding = self.embedding,
            )
            

    def _create_collection(self):
        """Create a collection for vehicles catalog."""
        if not self.vector_store_client.collection_exists(self.collection_name):
            self.vector_store_client.create_collection(
                collection_name=self.collection_name,
                vectors_config = VectorParams(
                    size = self.vector_dimension,
                    distance = Distance.COSINE,
                )
            )


    def _loadJSONDumpFile(self, dump_file: str):
        loader = JSONLoader(
            file_path=dump_file,
            jq_schema=".[]",
            text_content=False
        )

        docs = loader.load()
        for doc in docs:
            doc.metadata["text"] = doc.page_content

        return docs

    def _split_in_chunks(self, documents: List[Document]) -> List[Document]:
        chunks = []
        flatted_key_pattern = r"_\d+$"
        for doc in documents:
            metadata = doc.metadata
            flat_json = flatten(json.loads(doc.page_content))
            for real_key, value in flat_json.items():
                key = re.sub(flatted_key_pattern, "", real_key)
                chunk = ""
                if isinstance(value, str):
                    chunk = f"\"{key}\":\"{value}\""          
                else:
                    chunk = f"\"{key}\":{value}"

                chunks.append(Document(chunk, metadata=metadata))

        return chunks


    def ingest_data_from_json_dump(self, json_dump: str):
        self.logger.info("Data Ingestion in progress...")
        if not self.vector_store_client.collection_exists(self.collection_name):
             self._create_collection()
        documents = self._loadJSONDumpFile(json_dump)
        chunks = self._split_in_chunks(documents)
        self.logger.info(f"Loading {len(chunks)} chunks from {len(documents)} documents")
        self.vector_store.add_documents(chunks)
        self.logger.info("Data Ingestion is done")


    def as_retriever(self, **kwargs: Any):
        self.logger.info("Returning CatalogManager as vector store retriever")
        return self.vector_store.as_retriever(kwargs=kwargs)


@lru_cache
def get_catalog_manager() -> CatalogManager:
    """Get or create the CatalogManager singleton instance."""
    return CatalogManager()

