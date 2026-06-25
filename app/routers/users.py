import os
import uuid
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session

from ..core.config import settings
from ..core.database import get_db
from ..core.security import get_current_user
from ..models.user import User
from ..models.pathway import SavedPathway
from ..models.job import JobApplication
from ..schemas.user import UserProfile, UserProfileUpdate, UserStats

router = APIRouter(prefix="/users", tags=["Users"])

ALLOWED_EXTENSIONS = {".pdf", ".doc", ".docx"}


def _profile_completion(user: User) -> int:
    """Calculate profile completion percentage (0-100)."""
    checks = [
        bool(user.first_name),
        bool(user.last_name),
        bool(user.mobile),
        bool(user.dob),
        bool(user.country),
        bool(user.current_status),
        bool(user.skills),
        bool(user.educational_details),
        bool(user.preferred_countries),
        bool(user.preferred_career),
    ]
    return int(sum(checks) / len(checks) * 100)


@router.get("/me", response_model=UserProfile)
def get_profile(current_user: User = Depends(get_current_user)):
    return current_user


@router.put("/me", response_model=UserProfile)
def update_profile(
    data: UserProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    update_data = data.model_dump(exclude_none=True)

    # Flatten educationalDetails → individual JSON column
    if "educational_details" in update_data and update_data["educational_details"]:
        current_user.educational_details = update_data.pop("educational_details")

    for field, value in update_data.items():
        if hasattr(current_user, field):
            setattr(current_user, field, value)

    db.commit()
    db.refresh(current_user)
    return current_user


@router.get("/me/stats", response_model=UserStats)
def get_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    saved_count = (
        db.query(SavedPathway).filter(SavedPathway.user_id == current_user.id).count()
    )
    saved_pathways = (
        db.query(SavedPathway).filter(SavedPathway.user_id == current_user.id).all()
    )
    countries = {p.country for p in saved_pathways if p.country}

    # Count real job applications
    app_count = (
        db.query(JobApplication).filter(JobApplication.user_id == current_user.id).count()
    )

    return UserStats(
        pathways_generated=len(saved_pathways),
        saved_pathways=saved_count,
        countries_evaluated=len(countries) if countries else 15,
        profile_completion=_profile_completion(current_user),
        applications=app_count,
    )


# ── Resume Upload (local dev mode) ────────────────────────────────────────────

@router.post("/me/resume")
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Upload a resume file. Stored locally in dev mode."""
    # Validate extension
    ext = os.path.splitext(file.filename or "")[-1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"File type not allowed. Accepted: {', '.join(ALLOWED_EXTENSIONS)}"
        )

    # Ensure upload dir exists
    os.makedirs(settings.upload_dir, exist_ok=True)

    # Save with unique name to avoid collisions
    unique_name = f"{current_user.id}_{uuid.uuid4().hex}{ext}"
    file_path = os.path.join(settings.upload_dir, unique_name)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    # Store the relative URL on user profile
    resume_url = f"/uploads/{unique_name}"
    current_user.resume_url = resume_url
    db.commit()

    print(f"[DEV] Resume saved: {file_path}")

    return {
        "message": "Resume uploaded successfully",
        "resume_url": resume_url,
        "filename": file.filename,
        "size_bytes": len(content),
    }
