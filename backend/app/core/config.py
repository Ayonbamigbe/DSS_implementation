from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    PROJECT_NAME: str = "Hybrid Admission DSS"
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str = "sqlite:///./admission_dss.db"
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "https://dss-implementation.vercel.app",
    ]
    CORS_ORIGIN_REGEX: str = r"https://.*(\.vercel\.app|\.netlify\.app|\.onrender\.com|\.koyeb\.app)"

    SECRET_KEY: str = "dss-super-secret-key-change-in-production-2025"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 120
    ADMIN_USERNAME: str = "admin"
    ADMIN_PASSWORD: str = "admin2025"
    ADMIN_PASSCODE: str = "admission-dss-admin"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"
    )


settings = Settings()
