from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./learnplat.db"
    SECRET_KEY: str = "default-secret-key"
    APP_NAME: str = "LearnPlat"
    DEBUG: bool = False

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
