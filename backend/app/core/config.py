from pydantic_settings import BaseSettings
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
    ]
    CORS_ORIGIN_REGEX: str = r"https://.*(\.vercel\.app|\.netlify\.app|\.onrender\.com|\.koyeb\.app)"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
