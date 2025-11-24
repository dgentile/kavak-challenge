from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", env_file_encoding="utf-8")

    # Set Models for the agent
    # OpenAI | Groq
    AGENT_MODELS: str = "OpenAI"

    # Groq Models
    GROQ_API_KEY: str    
    GROQ_TEXT_MODEL_NAME: str = "llama-3.3-70b-versatile"
    GROQ_SMALL_TEXT_MODEL_NAME: str = "llama-3.1-8b-instant"

    # OpenAI
    OPENAI_API_KEY: str
    OPENAI_TEXT_MODEL_NAME: str = "gpt-4o-2024-08-06"
    OPENAI_SMALL_TEXT_MODEL_NAME: str = "gpt-4o-mini-2024-07-18"

    # Vector Store Settings
    QDRANT_API_KEY: str | None
    QDRANT_URL: str

    # Graph Tracking Settings
    LANGFUSE_TRACKING: bool = False

    TOTAL_MESSAGES_SUMMARY_TRIGGER: int = 20
    TOTAL_MESSAGES_AFTER_SUMMARY: int = 5

    # Memory Settings
    MEMORY_TOP_K: int = 3    
    SHORT_TERM_MEMORY_DB_PATH: str = "/app/data/memory.db"

    # Vehicles Catalog RAG Tool Settings
    VCATALOG_SIMILARITY_SCORE_THRESHOLD: float = 0.2
    VCATALOG_RESULTS_TOP_K: int = 5

settings = Settings()