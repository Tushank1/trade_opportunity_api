from typing import List
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )
    
    # App Settings
    app_name: str = Field(default="Trade Opportunities API", env="APP_NAME")
    app_version: str = Field(default="1.0.0", env="APP_VERSION")
    debug: bool = Field(default=True, env="DEBUG")
    allowed_hosts: List[str] = Field(default=["localhost", "127.0.0.1"], env="ALLOWED_HOSTS")
    
    # JWT Settings
    jwt_secret_key: str = Field(..., env="JWT_SECRET_KEY")
    jwt_algorithm: str = Field(..., env="JWT_ALGORITHM")
    access_token_expire_minutes: int = Field(default=60, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    
    # Gemini Settings
    gemini_api_key: str = Field(..., env="GEMINI_API_KEY")
    gemini_model: str = Field(..., env="GEMINI_MODEL")
    
    # Rate limiting
    rate_limit_requests: int = Field(..., env="RATE_LIMIT_REQUESTS")
    rate_limit_window_seconds: int = Field(..., env="RATE_LIMIT_WINDOW_SECONDS")
    
print("Loading environment variables...")
settings = Settings()