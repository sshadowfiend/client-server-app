from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


SRC_PATH = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):

    model_config = SettingsConfigDict(env_file=SRC_PATH / ".env")

    DB_URL: str

    DEBUG: bool

    APP_HOST: str
    APP_PORT: int
    APP_NAME: str


settings = Settings()
