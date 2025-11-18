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

    QDRANT_API_KEY: str | None
    QDRANT_URL: str

    LANGFUSE_TRACKING: bool = False

    TOTAL_MESSAGES_SUMMARY_TRIGGER: int = 20
    TOTAL_MESSAGES_AFTER_SUMMARY: int = 5

    MEMORY_TOP_K: int = 3
    
    SHORT_TERM_MEMORY_DB_PATH: str = "/app/data/memory.db"

settings = Settings()