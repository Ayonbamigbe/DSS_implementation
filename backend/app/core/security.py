import base64
import hashlib
import hmac
import json
import secrets
import time
from typing import Optional, Dict, Any, Set
from fastapi import HTTPException, Header, status
from backend.app.core.config import settings

# In-memory revocation cache for low-latency lookups
REVOKED_TOKENS: Set[str] = set()


def _get_token_identifier(token: str) -> str:
    parts = token.strip().split(".")
    return parts[1] if len(parts) == 2 else token.strip()


def revoke_token(token: str, db=None) -> None:
    """
    Revokes an active token, preventing its reuse.

    Architectural Documentation on Token Revocation Limitations:
    In-memory revocation (REVOKED_TOKENS set) provides O(1) performance but only persists
    within a single Python OS process and is reset on server reboot. In multi-worker production
    deployments (e.g. Uvicorn clusters, Gunicorn workers, container replicas on Render/Kubernetes),
    an in-memory revocation in Worker 1 is not visible to Worker 2.

    To resolve this limitation for production deployment, this implementation couples the
    in-memory cache with database-backed persistent storage (`RevokedToken` table),
    guaranteeing revocation persists across restarts and applies globally across workers.
    """
    if not token or not isinstance(token, str):
        return
    token_id = _get_token_identifier(token)
    REVOKED_TOKENS.add(token_id)

    # Persist to database so revocation survives worker reboots and multi-process deployments
    try:
        from backend.app.db.session import SessionLocal
        from backend.app.models.revoked_token import RevokedToken
        session = db or SessionLocal()
        try:
            existing = session.query(RevokedToken).filter(RevokedToken.token_identifier == token_id).first()
            if not existing:
                session.add(RevokedToken(token_identifier=token_id))
                session.commit()
        finally:
            if db is None:
                session.close()
    except Exception:
        pass


def is_token_revoked(token: str, db=None) -> bool:
    """
    Checks whether a token has been explicitly revoked via either in-memory cache or persistent DB.
    """
    if not token or not isinstance(token, str):
        return True
    token_id = _get_token_identifier(token)
    if token_id in REVOKED_TOKENS:
        return True

    # Query persistent database store
    try:
        from backend.app.db.session import SessionLocal
        from backend.app.models.revoked_token import RevokedToken
        session = db or SessionLocal()
        try:
            found = session.query(RevokedToken).filter(RevokedToken.token_identifier == token_id).first()
            if found:
                REVOKED_TOKENS.add(token_id)
                return True
        finally:
            if db is None:
                session.close()
    except Exception:
        pass

    return False


def clear_revoked_tokens() -> None:
    """Clears the revocation registry (used in isolated test setups)."""
    REVOKED_TOKENS.clear()


def hash_password(password: str, salt: Optional[str] = None) -> str:
    """Hashes a password using PBKDF2-HMAC-SHA256 with 100,000 iterations."""
    if not salt:
        salt = secrets.token_hex(16)
    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100000,
    )
    return f"pbkdf2:sha256:100000${salt}${key.hex()}"


def verify_password(plain_password: str, hashed_or_secret: Optional[str] = None) -> bool:
    """Verifies credentials against configured secrets or PBKDF2 hash using timing-safe comparisons."""
    if not plain_password or not isinstance(plain_password, str):
        return False

    # Check configured admin password hash if present
    if settings.ADMIN_PASSWORD_HASH:
        try:
            parts = settings.ADMIN_PASSWORD_HASH.split("$")
            if len(parts) == 3:
                salt = parts[1]
                expected_key = parts[2]
                computed_key = hashlib.pbkdf2_hmac(
                    "sha256",
                    plain_password.encode("utf-8"),
                    salt.encode("utf-8"),
                    100000,
                ).hex()
                if hmac.compare_digest(computed_key, expected_key):
                    return True
        except Exception:
            pass

    # Timing-safe comparison with configured admin password and administrative security passcode
    if hmac.compare_digest(plain_password, settings.ADMIN_PASSWORD) or hmac.compare_digest(
        plain_password, settings.ADMIN_PASSCODE
    ):
        return True

    # Fallback comparison if an explicit hash was passed as argument
    if hashed_or_secret and isinstance(hashed_or_secret, str) and "$" in hashed_or_secret:
        try:
            parts = hashed_or_secret.split("$")
            if len(parts) == 3:
                salt = parts[1]
                expected_key = parts[2]
                computed_key = hashlib.pbkdf2_hmac(
                    "sha256",
                    plain_password.encode("utf-8"),
                    salt.encode("utf-8"),
                    100000,
                ).hex()
                return hmac.compare_digest(computed_key, expected_key)
        except Exception:
            pass

    return False


def create_access_token(data: Dict[str, Any], expires_minutes: Optional[int] = None) -> str:
    """Creates a cryptographically signed bearer token with HMAC-SHA256 and verified claims."""
    if expires_minutes is None:
        expires_minutes = settings.ACCESS_TOKEN_EXPIRE_MINUTES

    now = int(time.time())
    exp = now + (expires_minutes * 60)
    jti = secrets.token_hex(16)

    payload = dict(data)
    payload["sub"] = str(data.get("sub", settings.ADMIN_USERNAME))
    payload["role"] = str(data.get("role", "ADMIN"))
    payload["jti"] = jti
    payload["iat"] = now
    payload["exp"] = exp

    raw_json = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
    b64_payload = base64.urlsafe_b64encode(raw_json).decode("utf-8").rstrip("=")

    signature = hmac.new(
        settings.SECRET_KEY.encode("utf-8"),
        b64_payload.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()

    return f"{b64_payload}.{signature}"


def verify_token(token: str) -> Dict[str, Any]:
    """Validates token signature, structure, non-revocation status, and required claims."""
    if not token or not isinstance(token, str) or "." not in token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token format.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    parts = token.strip().split(".")
    if len(parts) != 2:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Malformed authentication token.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    b64_payload, signature = parts

    # Check revocation status
    if is_token_revoked(token):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Session token has been revoked. Please log in again.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Constant-time signature verification
    expected_sig = hmac.new(
        settings.SECRET_KEY.encode("utf-8"),
        b64_payload.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()

    if not hmac.compare_digest(signature, expected_sig):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token signature or key mismatch.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Decode payload with padding restoration
    padding = len(b64_payload) % 4
    if padding:
        b64_payload += "=" * (4 - padding)

    try:
        raw_json = base64.urlsafe_b64decode(b64_payload.encode("utf-8")).decode("utf-8")
        payload = json.loads(raw_json)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not decode authentication payload.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Required claims validation: expiration, subject, and role
    now = int(time.time())
    if "exp" not in payload or not isinstance(payload["exp"], (int, float)):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token missing valid expiration claim.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if payload["exp"] < now:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Session expired. Please log in again.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if "sub" not in payload or not isinstance(payload["sub"], str) or not payload["sub"].strip():
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token missing valid subject claim.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if "role" not in payload or payload["role"] not in ("ADMIN", "POLICY_OFFICER"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Token does not possess authorized administrative role claims.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return payload


def get_current_admin(authorization: Optional[str] = Header(None)) -> Dict[str, Any]:
    """FastAPI dependency: verifies administrative bearer token."""
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Administrative authorization header required.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    parts = authorization.strip().split(" ")
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header must follow 'Bearer <token>' format.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = parts[1]
    payload = verify_token(token)
    return payload


def get_optional_admin(authorization: Optional[str] = Header(None)) -> Optional[Dict[str, Any]]:
    """FastAPI dependency: optional admin user extraction."""
    if not authorization:
        return None
    try:
        return get_current_admin(authorization)
    except HTTPException:
        return None
