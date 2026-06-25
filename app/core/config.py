from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Optional


class Settings(BaseSettings):
    # JWT
    secret_key: str = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 10080  # 7 days

    # PostgreSQL
    database_url: str = "postgresql://global_ai_database_user:8aXDl8aB6CJD7qgNWroond8dnYK7hxK6@dpg-d7s8b2egvqtc73bu3i80-a/global_ai_database"

    # Google OAuth
    google_client_id: str = ""

    google_client_secret: str = ""
    google_redirect_uri: str = "https://global-ai-pathways-2.onrender.com/auth/google/callback"
    frontend_url: str = "https://globalpathways.ai"

    # ML Models directory (inside backend/app/ml/models/)
    ml_model_dir: str = "./app/ml/models"

    # SMTP Email (leave blank for DEV MODE — prints to console)
    smtp_host: str = ""
    smtp_port: int = 465
    smtp_user: str = ""
    smtp_pass: str = ""

    # Resume uploads (local dev mode — stored in backend/uploads/)
    upload_dir: str = "./uploads"
    otp_expire_minutes: int = 15

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}



@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
