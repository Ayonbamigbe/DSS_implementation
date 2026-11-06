from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Optional


class Settings(BaseSettings):
    PROJECT_NAME: str = "Hybrid Admission DSS"
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str = "sqlite:///./admission_dss.db"
    ENVIRONMENT: str = "development"

    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "https://dss-implementation.vercel.app",
    ]
    CORS_ORIGIN_REGEX: str = r"https://.*(\.vercel\.app|\.netlify\.app|\.onrender\.com|\.koyeb\.app)"

    # Cryptographically isolated signing keys and credentials (overridable via env)
    SECRET_KEY: str = "dss-dev-eval-signing-key-32-chars-minimum-token-protection-2026"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 120
    ADMIN_USERNAME: str = "admin"
    ADMIN_PASSWORD: str = "dss-adm-SecurePass#2026"
    ADMIN_PASSCODE: str = "dss-staff-key-2026"
    ADMIN_PASSWORD_HASH: Optional[str] = None
    TOKEN_REVOCATION_ENABLED: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"
    )

    @model_validator(mode="after")
    def validate_security_configuration(self):
        """Enforces strict production configuration safeguards to prevent insecure deployments."""
        is_prod = self.ENVIRONMENT.strip().lower() in ("production", "prod")

        if is_prod:
            weak_key_patterns = (
                "change-in-production",
                "admin2025",
                "admission-dss-admin",
                "secret",
                "dss-dev-eval",
                "123456",
                "password",
            )
            if len(self.SECRET_KEY) < 32 or any(p in self.SECRET_KEY.lower() for p in weak_key_patterns):
                raise ValueError(
                    "CRITICAL SECURITY CONFIGURATION ERROR: SECRET_KEY must be a distinct, "
                    "cryptographically strong key of at least 32 characters in production. "
                    "You must set SECRET_KEY via environment variable."
                )

            if len(self.ADMIN_PASSWORD) < 12 or any(
                p in self.ADMIN_PASSWORD.lower() for p in ("admin2025", "password", "12345678", "dss-adm-securepass")
            ):
                raise ValueError(
                    "CRITICAL SECURITY CONFIGURATION ERROR: ADMIN_PASSWORD must be at least 12 characters "
                    "and cannot be a default or known dictionary password in production. "
                    "You must set ADMIN_PASSWORD via environment variable."
                )

            if len(self.ADMIN_PASSCODE) < 8 or any(
                p in self.ADMIN_PASSCODE.lower()
                for p in ("admission-dss-admin", "admin2025", "passcode", "dss-staff-key")
            ):
                raise ValueError(
                    "CRITICAL SECURITY CONFIGURATION ERROR: ADMIN_PASSCODE must be at least 8 characters "
                    "and cannot be a default passcode in production. "
                    "You must set ADMIN_PASSCODE via environment variable."
                )

        return self


settings = Settings()
