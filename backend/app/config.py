from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    supabase_url: str = ""
    supabase_anon_key: str = ""
    supabase_service_role_key: str = ""
    openai_api_key: str = ""
    openai_assistant_id: str = ""
    langsmith_api_key: str = ""
    langsmith_project: str = "rag-masterclass"
    langsmith_tracing: str = "true"
    cors_origins: str = "http://localhost:5173"


settings = Settings()
