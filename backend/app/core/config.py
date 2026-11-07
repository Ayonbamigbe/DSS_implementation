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

    # Cryptographic keys and administrative credentials (loaded from environment or .env)
    SECRET_KEY: str = ""
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 120
    ADMIN_USERNAME: str = "admin"
    ADMIN_PASSWORD: str = ""
    ADMIN_PASSCODE: str = ""
    ADMIN_PASSWORD_HASH: Optional[str] = None
    TOKEN_REVOCATION_ENABLED: bool = True
    INSTANCE_ID: str = ""
    TESTING: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"
    )

    @model_validator(mode="after")
    def validate_security_configuration(self):
        """Enforces strict environment configuration safeguards to prevent insecure deployments."""
        if not self.INSTANCE_ID:
            import uuid
            self.INSTANCE_ID = f"dss_inst_{uuid.uuid4().hex[:12]}"

        env_clean = self.ENVIRONMENT.strip().lower()
        is_prod = env_clean in ("production", "prod")
        is_test = env_clean in ("test", "testing")

        # 1. Test Environment Isolation Defaults (preserves test suite compatibility)
        if is_test:
            if not self.SECRET_KEY:
                self.SECRET_KEY = "test-isolated-signing-key-minimum-32-chars-2026"
            if not self.ADMIN_PASSWORD:
                self.ADMIN_PASSWORD = "dss-adm-SecurePass#2026"
            if not self.ADMIN_PASSCODE:
                self.ADMIN_PASSCODE = "dss-staff-key-2026"
            self.CORS_ORIGIN_REGEX = (
                r"(https://.*(\.vercel\.app|\.netlify\.app|\.onrender\.com|\.koyeb\.app)"
                r"|http://(127\.0\.0\.1|localhost)(:\d+)?)"
            )
            return self

        # 2. Production Strict Safeguards (Rejects default, weak, or placeholder credentials)
        if is_prod:
            placeholder_patterns = (
                "change-in-production",
                "admin2025",
                "admission-dss-admin",
                "secret",
                "placeholder",
                "dss-dev-eval",
                "123456",
                "password",
                "dev-only",
                "test-",
            )
            if not self.SECRET_KEY or len(self.SECRET_KEY) < 32 or any(
                p in self.SECRET_KEY.lower() for p in placeholder_patterns
            ):
                raise ValueError(
                    "CRITICAL SECURITY CONFIGURATION ERROR: SECRET_KEY must be a distinct, "
                    "cryptographically strong key of at least 32 characters in production. "
                    "You must set SECRET_KEY via environment variable or production secret store."
                )

            if not self.ADMIN_PASSWORD or len(self.ADMIN_PASSWORD) < 12 or any(
                p in self.ADMIN_PASSWORD.lower() for p in ("admin2025", "password", "12345678", "dss-adm", "dev-")
            ):
                raise ValueError(
                    "CRITICAL SECURITY CONFIGURATION ERROR: ADMIN_PASSWORD must be at least 12 characters "
                    "and cannot be a default or dictionary password in production. "
                    "You must set ADMIN_PASSWORD via environment variable."
                )

            if not self.ADMIN_PASSCODE or len(self.ADMIN_PASSCODE) < 8 or any(
                p in self.ADMIN_PASSCODE.lower()
                for p in ("admission-dss-admin", "admin2025", "passcode", "dss-staff", "dev-")
            ):
                raise ValueError(
                    "CRITICAL SECURITY CONFIGURATION ERROR: ADMIN_PASSCODE must be at least 8 characters "
                    "and cannot be a default passcode in production. "
                    "You must set ADMIN_PASSCODE via environment variable."
                )
            return self

        # 3. Development Fallbacks (with explicit security notice)
        if not self.SECRET_KEY:
            self.SECRET_KEY = "dev-only-ephemeral-signing-key-32-chars-2026"
        if not self.ADMIN_PASSWORD:
            self.ADMIN_PASSWORD = "dev-admin-pass-2026"
        if not self.ADMIN_PASSCODE:
            self.ADMIN_PASSCODE = "dev-staff-key-2026"

        return self


settings = Settings()
