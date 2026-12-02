import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


SRC_PATH = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):

    model_config = SettingsConfigDict(env_file=SRC_PATH / ".env")

    ASYNC_DB_URL: str
    SYNC_DB_URL: str
    TEST_DB_URL: str
    DEBUG: bool = True
    APP_HOST: str = "localhost"
    APP_PORT: int = 8000
    APP_NAME: str = "client-server-app"


settings = Settings()
