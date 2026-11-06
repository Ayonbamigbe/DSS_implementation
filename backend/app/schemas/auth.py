from pydantic import BaseModel, ConfigDict
from typing import Optional, List


class LoginRequest(BaseModel):
    username: Optional[str] = "admin"
    password: Optional[str] = None
    passcode: Optional[str] = None

    model_config = ConfigDict(extra="ignore")


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    role: str
    username: str

    model_config = ConfigDict(from_attributes=True)


class UserOut(BaseModel):
    username: str
    role: str
    permissions: List[str]

    model_config = ConfigDict(from_attributes=True)

