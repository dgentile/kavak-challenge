from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", env_file_encoding="utf-8")

    # OpenAI
    OPENAI_API_KEY: str
    OPENAI_TEXT_MODEL_NAME: str = "gpt-4o-2024-08-06"
    OPENAI_SMALL_TEXT_MODEL_NAME: str = "gpt-4o-mini-2024-07-18"

    # Qdrant Vector DB Settings
    QDRANT_API_KEY: str | None
    QDRANT_URL: str

    # Vector Store Settings
    COLLECTION_NAME: str = "vehicles_catalog"
    MAX_CHUNK_SIZE: int = 100
    VECTOR_DIMENSION: int = 1536 # OpenAI Embeddings are 1536-dimensional
    SIMILARITY_THRESHOLD: float = 0.9
    
settings = Settings()