from urllib.parse import urlencode
from typing import Optional

import httpx
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from ..models.user import User
from ..core.security import hash_password, verify_password, create_access_token
from ..schemas.auth import SignupRequest, LoginRequest


def create_user(db: Session, data: SignupRequest) -> User:
    if db.query(User).filter(User.email == data.email).first():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
    user = User(
        email=data.email,
        hashed_password=hash_password(data.password),
        first_name=data.first_name,
        last_name=data.last_name,
        mobile=data.mobile,
        country_code=data.country_code,
        dob=data.dob,
        country=data.country,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, data: LoginRequest) -> User:
    user = db.query(User).filter(User.email == data.email).first()
    if not user or not user.hashed_password or not verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )
    return user


def generate_token(user: User) -> str:
    return create_access_token({"sub": str(user.id)})


# ── Google OAuth ──────────────────────────────────────────────────────────────

def build_google_oauth_url(client_id: str, redirect_uri: str) -> str:
    params = {
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "offline",
        "prompt": "select_account",
    }
    return f"https://accounts.google.com/o/oauth2/v2/auth?{urlencode(params)}"


async def exchange_google_code(
    code: str, client_id: str, client_secret: str, redirect_uri: str
) -> dict:
    async with httpx.AsyncClient() as client:
        token_resp = await client.post(
            "https://oauth2.googleapis.com/token",
            data={
                "code": code,
                "client_id": client_id,
                "client_secret": client_secret,
                "redirect_uri": redirect_uri,
                "grant_type": "authorization_code",
            },
        )
        token_data = token_resp.json()
        if "error" in token_data:
            raise HTTPException(status_code=400, detail=f"Google OAuth error: {token_data['error']}")

        user_resp = await client.get(
            "https://www.googleapis.com/oauth2/v2/userinfo",
            headers={"Authorization": f"Bearer {token_data['access_token']}"},
        )
        return user_resp.json()


def get_or_create_google_user(db: Session, google_info: dict) -> tuple[User, bool]:
    # Find by google_id first
    user = db.query(User).filter(User.google_id == google_info["id"]).first()
    if user:
        return user, False

    # Find by email — link google_id to existing account
    user = db.query(User).filter(User.email == google_info["email"]).first()
    if user:
        user.google_id = google_info["id"]
        user.avatar_url = google_info.get("picture")
        user.email_verified = True  # Google verified the email
        db.commit()
        db.refresh(user)
        return user, False

    # Create brand new user
    user = User(
        email=google_info["email"],
        google_id=google_info["id"],
        first_name=google_info.get("given_name"),
        last_name=google_info.get("family_name"),
        avatar_url=google_info.get("picture"),
        hashed_password=None,
        email_verified=True,  # Google verified the email
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user, True
