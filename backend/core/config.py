from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

SRC_PATH = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):

    model_config = SettingsConfigDict(env_file=SRC_PATH / ".env")

    ASYNC_DB_URL: str
    SYNC_DB_URL: str
    APP_HOST: str
    APP_PORT: int
    APP_NAME: str


settings = Settings()
