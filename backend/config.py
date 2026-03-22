from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """
    Application configuration mapped directly to .env files or OS variables.
    Provides standard structuring over hardcoded constants.
    """
    ollama_url: str = "http://localhost:11434/api/chat"
    ollama_model: str = "mistral"
    confidence_threshold: float = 0.6
    database_url: str = "sqlite:///./chatbot.db"

    class Config:
        env_file = ".env"

# Active instance loaded once resolving application configurations
settings = Settings()
