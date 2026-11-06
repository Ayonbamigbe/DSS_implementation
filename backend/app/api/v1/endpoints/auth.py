from fastapi import APIRouter, HTTPException, Depends, Header, status
from typing import Optional
from backend.app.schemas.auth import LoginRequest, LoginResponse, UserOut
from backend.app.core.config import settings
from backend.app.core.security import (
    create_access_token,
    verify_password,
    get_current_admin,
    revoke_token,
)

router = APIRouter()


@router.post("/login", response_model=LoginResponse)
def login_admin(payload: LoginRequest):
    """
    Authenticates administrative policy officers and issues a signed bearer token.
    Accepts username + password or institutional admin security passcode.
    """
    candidate_secret = payload.password or payload.passcode
    if not candidate_secret or not isinstance(candidate_secret, str) or not candidate_secret.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password or administrative security key is required.",
        )

    # Protect against excessively large payloads
    if len(candidate_secret) > 256:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Authentication credential exceeds maximum length.",
        )

    # If username is provided, enforce matching
    if payload.username and isinstance(payload.username, str):
        if payload.username.strip() != settings.ADMIN_USERNAME:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid administrative credentials or security passcode.",
            )

    # Validate against configured admin secrets using constant-time comparison
    is_valid = verify_password(candidate_secret.strip())

    if not is_valid:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid administrative credentials or security passcode.",
        )

    username = payload.username or settings.ADMIN_USERNAME
    role = "ADMIN"

    token = create_access_token(
        data={"sub": username, "role": role},
        expires_minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES,
    )

    return LoginResponse(
        access_token=token,
        token_type="bearer",
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        role=role,
        username=username,
    )


@router.get("/me", response_model=UserOut)
def get_current_user_profile(current_user: dict = Depends(get_current_admin)):
    """Returns the authenticated administrative user's session profile and permissions."""
    return UserOut(
        username=current_user.get("sub", "admin"),
        role=current_user.get("role", "ADMIN"),
        permissions=["policy:read", "policy:write", "rule:approve", "rule:reject"],
    )


@router.post("/logout")
def logout_admin(
    authorization: Optional[str] = Header(None),
    current_user: dict = Depends(get_current_admin),
):
    """Terminates administrative session and revokes the active bearer token."""
    if authorization:
        parts = authorization.strip().split(" ")
        if len(parts) == 2 and parts[0].lower() == "bearer":
            revoke_token(parts[1])

    return {"message": "Administrative session successfully terminated."}
