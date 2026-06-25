from typing import List

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import Optional

from ..core.database import get_db
from ..core.security import get_current_user
from ..models.user import User
from ..models.job import JobPosting, JobApplication
from ..schemas.job import JobCreate, JobUpdate, JobResponse
from ..services import job_service
from ..services.email_service import send_application_confirmation

router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.get("", response_model=List[dict])
def list_jobs(db: Session = Depends(get_db)):
    """Public endpoint — returns seed (internal) jobs + employer-posted jobs."""
    return job_service.list_jobs(db)


@router.post("", response_model=JobResponse, status_code=201)
def create_job(
    data: JobCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return job_service.create_job(db, current_user.id, data)


@router.put("/{job_id}", response_model=JobResponse)
def update_job(
    job_id: int,
    data: JobUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return job_service.update_job(db, current_user.id, job_id, data)


@router.delete("/{job_id}", status_code=204)
def delete_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    job_service.delete_job(db, current_user.id, job_id)


# ── Job Applications ──────────────────────────────────────────────────────────

class ApplyRequest(BaseModel):
    cover_letter: Optional[str] = None


@router.post("/{job_id}/apply", status_code=201)
def apply_to_job(
    job_id: int,
    data: ApplyRequest = ApplyRequest(),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Apply to a job posting. Saves application and sends confirmation email."""
    job = db.query(JobPosting).filter(JobPosting.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    # Prevent duplicate applications
    existing = db.query(JobApplication).filter(
        JobApplication.job_id == job_id,
        JobApplication.user_id == current_user.id,
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail="You have already applied to this job")

    application = JobApplication(
        job_id=job_id,
        user_id=current_user.id,
        cover_letter=data.cover_letter,
        resume_url=current_user.resume_url,
        status="pending",
    )
    db.add(application)
    db.commit()
    db.refresh(application)

    # Send confirmation email
    send_application_confirmation(
        to=current_user.email,
        name=current_user.first_name or "there",
        job_title=job.title,
        company=job.company or "GlobalPathways",
    )

    return {
        "message": "Application submitted successfully",
        "application_id": application.id,
        "status": application.status,
        "job_title": job.title,
        "company": job.company,
    }


@router.get("/my-applications")
def my_applications(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List all jobs the current user has applied to."""
    apps = (
        db.query(JobApplication)
        .filter(JobApplication.user_id == current_user.id)
        .all()
    )
    return [
        {
            "application_id": a.id,
            "job_id": a.job_id,
            "job_title": a.job.title if a.job else None,
            "company": a.job.company if a.job else None,
            "status": a.status,
            "applied_at": a.applied_at.isoformat() if a.applied_at else None,
        }
        for a in apps
    ]
