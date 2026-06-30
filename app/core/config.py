from functools import lru_cache
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # ===========================
    # JWT
    # ===========================
    secret_key: str = Field(
        default="change-me-for-local-dev",
        env="SECRET_KEY"
    )

    algorithm: str = Field(
        default="HS256",
        env="ALGORITHM"
    )

    access_token_expire_minutes: int = Field(
        default=10080,
        env="ACCESS_TOKEN_EXPIRE_MINUTES"
    )

    # ===========================
    # Database
    # ===========================
    database_url: str = Field(
        default="postgresql://postgres:786110@localhost:5432/globalpathways",
        env="DATABASE_URL"
    )

    # ===========================
    # Google OAuth
    # ===========================
    google_client_id: str = Field(
        default="",
        env="GOOGLE_CLIENT_ID"
    )

    google_client_secret: str = Field(
        default="",
        env="GOOGLE_CLIENT_SECRET"
    )

    google_redirect_uri: str = Field(
        default="http://localhost:8000/auth/google/callback",
        env="GOOGLE_REDIRECT_URI"
    )

    frontend_url: str = Field(
        default="http://localhost:5173",
        env="FRONTEND_URL"
    )

    backend_cors_origins: str = Field(
        default="",
        env="BACKEND_CORS_ORIGINS"
    )

    # ===========================
    # ML
    # ===========================
    ml_model_dir: str = Field(
        default="./app/ml/models"
    )

    # ===========================
    # Email
    # ===========================
    resend_api_key: Optional[str] = Field(
        default="",
        env="RESEND_API_KEY"
    )

    smtp_host: Optional[str] = Field(
        default="",
        env="SMTP_HOST"
    )

    smtp_port: int = Field(
        default=465,
        env="SMTP_PORT"
    )

    smtp_user: Optional[str] = Field(
        default="",
        env="SMTP_USER"
    )

    smtp_pass: Optional[str] = Field(
        default="",
        env="SMTP_PASS"
    )

    smtp_from: Optional[str] = Field(
        default="noreply@globalpathways.ai",
        env="SMTP_FROM"
    )

    # ===========================
    # Tavily Search API
    # ===========================
    tavily_api_key: Optional[str] = Field(
        default="",
        env="TAVILY_API_KEY"
    )

    # ===========================
    # Uploads
    # ===========================
    upload_dir: str = Field(
        default="./uploads"
    )

    otp_expire_minutes: int = Field(
        default=15
    )

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore"     # Ignore extra .env variables
    }

    @property
    def cors_origins(self) -> list[str]:
        configured = [
            origin.strip().rstrip("/")
            for origin in self.backend_cors_origins.split(",")
            if origin.strip()
        ]

        defaults = [
            self.frontend_url,
            "http://localhost:5173",
            "http://127.0.0.1:5173",
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "http://localhost:4173",
            "http://127.0.0.1:4173",
            "https://globalpathways.ai",
            "https://www.globalpathways.ai",
            "https://global-ai-pathways-2-1.onrender.com",
        ]

        return list(
            dict.fromkeys(
                origin.rstrip("/")
                for origin in [*configured, *defaults]
                if origin
            )
        )


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()