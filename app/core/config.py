from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Open Dataset API Platform"
    app_version: str = "1.0.0"
    database_url: str = "sqlite:///./open_dataset.db"
    api_key: str = "change-this-api-key"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
