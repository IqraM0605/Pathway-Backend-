from pydantic import BaseModel, EmailStr , validator
from typing import Optional
from .user import UserPublic


class SignupRequest(BaseModel):
    email: EmailStr
    password: str
    first_name: str
    last_name: str
    mobile: Optional[str] = None
    country_code: Optional[str] = "+91"
    dob: Optional[str] = None
    country: Optional[str] = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserPublic


class GoogleCallbackQuery(BaseModel):
    code: str
    state: Optional[str] = None
