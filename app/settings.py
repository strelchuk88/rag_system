import pathlib

from pydantic import PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = pathlib.Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    DEBUG: bool
    DATABASE_URL: PostgresDsn

    # LLM
    GEMINI_API_KEY: str
    EMBEDDING_MODEL: str
    CHAT_MODEL: str
    CHAT_MODEL_PROVIDER: str
    DIMENSIONS: int
    SYSTEM_PROMPT: str

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
    )


settings = Settings()
