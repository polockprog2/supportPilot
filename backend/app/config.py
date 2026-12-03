from pydantic_settings import BaseSettings,SettingsConfigDict
from pydantic import SecretStr

class Settings(BaseSettings):
    app_name: str = "SupportPilot"
    app_description: str = "AI-powered customer support platform"
    app_version: str = "0.1.0"
    
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "supportPilot"
    db_user: str = "supportPilot_user"
    db_password: SecretStr 
    
    model_config = SettingsConfigDict(
        env_file =  ".env",
        env_file_encoding =  "utf-8",
    )
    
settings = Settings()