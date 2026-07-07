from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str
    database_url: str
    debug: bool = False
    vector_db_path: str

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()

