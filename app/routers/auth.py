from fastapi import APIRouter, Depends, HTTPException, Request, BackgroundTasks
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session
from datetime import datetime, timezone

from ..core.database import get_db
from ..core.config import settings
from ..schemas.auth import SignupRequest, LoginRequest, TokenResponse
from ..schemas.user import UserPublic
from ..services import auth_service
from ..services.email_service import (
    generate_otp, send_verification_otp, send_password_reset
)

router = APIRouter(prefix="/auth", tags=["Auth"])


def is_otp_expired(created_at: datetime) -> bool:
    """Check if OTP has expired based on config expiry time."""
    if not created_at:
        return True
    elapsed_minutes = (datetime.now(timezone.utc) - created_at).total_seconds() / 60
    return elapsed_minutes > settings.otp_expire_minutes


# ── Signup (sends OTP) ────────────────────────────────────────────────────────

@router.post("/signup", status_code=201)
def signup(data: SignupRequest, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    """Register user and send verification OTP to email (non-blocking)."""
    user = auth_service.create_user(db, data)
    otp = generate_otp()
    user.verification_code = otp
    user.verification_code_created = datetime.now(timezone.utc)
    db.commit()
    # Send email in background — don't block the response
    background_tasks.add_task(send_verification_otp, user.email, user.first_name or "there", otp)
    return {"message": "Account created. Please check your email for a 6-digit verification code."}


# ── Email verification ────────────────────────────────────────────────────────

class VerifyEmailRequest(BaseModel):
    email: str
    code: str

@router.post("/verify-email", response_model=TokenResponse)
def verify_email(data: VerifyEmailRequest, db: Session = Depends(get_db)):
    """Confirm OTP and mark email as verified. Returns JWT."""
    from ..models.user import User
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.email_verified:
        # Already verified — just return a token
        token = auth_service.generate_token(user)
        return TokenResponse(access_token=token, user=UserPublic.model_validate(user))
    
    # Check if OTP exists and is valid
    if not user.verification_code:
        raise HTTPException(status_code=400, detail="No verification code found. Please sign up again.")
    
    # Check if OTP is expired
    if is_otp_expired(user.verification_code_created):
        raise HTTPException(status_code=400, detail="Verification code has expired. Please request a new one.")
    
    # Verify OTP matches
    if user.verification_code != data.code:
        raise HTTPException(status_code=400, detail="Invalid verification code")

    user.email_verified = True
    user.verification_code = None
    user.verification_code_created = None
    db.commit()
    db.refresh(user)

    token = auth_service.generate_token(user)
    return TokenResponse(access_token=token, user=UserPublic.model_validate(user))


# ── Login ─────────────────────────────────────────────────────────────────────

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = auth_service.authenticate_user(db, data)
    token = auth_service.generate_token(user)
    return TokenResponse(access_token=token, user=UserPublic.model_validate(user))


# ── Logout ────────────────────────────────────────────────────────────────────

@router.post("/logout")
def logout():
    """Stateless JWT logout — client must discard the token."""
    return {"message": "Logged out successfully"}


# ── Forgot password (sends OTP) ───────────────────────────────────────────────

class ForgotPasswordRequest(BaseModel):
    email: str

@router.post("/forgot-password")
def forgot_password(data: ForgotPasswordRequest, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    from ..models.user import User
    user = db.query(User).filter(User.email == data.email).first()
    # Always return 200 to prevent email enumeration
    if user:
        otp = generate_otp()
        user.reset_code = otp
        user.reset_code_created = datetime.now(timezone.utc)
        db.commit()
        # Send email in background — don't block the response
        background_tasks.add_task(send_password_reset, user.email, user.first_name or "there", otp)
    return {"message": "If that email exists, a password reset code has been sent."}


# ── Reset password ────────────────────────────────────────────────────────────

class ResetPasswordRequest(BaseModel):
    email: str
    code: str
    new_password: str

@router.post("/reset-password")
def reset_password(data: ResetPasswordRequest, db: Session = Depends(get_db)):
    from ..models.user import User
    from ..core.security import hash_password
    user = db.query(User).filter(User.email == data.email).first()
    if not user or not user.reset_code:
        raise HTTPException(status_code=400, detail="No password reset request found")
    
    # Check if reset code is expired
    if is_otp_expired(user.reset_code_created):
        raise HTTPException(status_code=400, detail="Reset code has expired. Please request a new one.")
    
    if user.reset_code != data.code:
        raise HTTPException(status_code=400, detail="Invalid reset code")
    
    if len(data.new_password) < 8:
        raise HTTPException(status_code=400, detail="Password must be at least 8 characters")

    user.hashed_password = hash_password(data.new_password)
    user.reset_code = None
    user.reset_code_created = None
    db.commit()
    return {"message": "Password has been reset successfully. You can now log in."}


# ── Google OAuth ──────────────────────────────────────────────────────────────

@router.get("/google")
def google_login():
    """Redirect the browser to Google's OAuth consent screen."""
    if not settings.google_client_id:
        raise HTTPException(status_code=501, detail="Google OAuth is not configured")
    url = auth_service.build_google_oauth_url(
        settings.google_client_id,
        settings.google_redirect_uri,
    )
    return RedirectResponse(url)


@router.get("/google/callback")
async def google_callback(code: str, db: Session = Depends(get_db)):
    """Exchange Google code for user info, create/find user, return JWT via redirect."""
    if not settings.google_client_id:
        raise HTTPException(status_code=501, detail="Google OAuth is not configured")

    google_info = await auth_service.exchange_google_code(
        code,
        settings.google_client_id,
        settings.google_client_secret,
        settings.google_redirect_uri,
    )
    user, is_new = auth_service.get_or_create_google_user(db, google_info)
    token = auth_service.generate_token(user)

    redirect_path = "/onboarding" if is_new else "/dashboard"
    return RedirectResponse(
        f"{settings.frontend_url}/auth?token={token}&name={user.first_name or ''}&redirect={redirect_path}"
    )
