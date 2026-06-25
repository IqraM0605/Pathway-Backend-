from typing import List, Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from ..models.job import JobPosting
from ..schemas.job import JobCreate, JobUpdate

# ── Seed data (GlobalPathways internal openings) ──────────────────────────────
_SEED_JOBS = [
    {
        "id": -1, "title": "Senior Full-Stack Engineer", "company": "GlobalPathways",
        "team": "Engineering", "location": "Remote (India / Europe)", "type": "Full-time",
        "level": "Senior", "salary_range": None, "is_external": False,
        "description": "Build and scale the core GlobalPathways platform. You'll work on AI-powered recommendation systems, data pipelines, and the web application.",
        "responsibilities": [
            "Architect and develop features across the full stack (React, Node.js, Python)",
            "Collaborate with AI/ML team on integrating recommendation models",
            "Improve platform performance, reliability, and scalability",
        ],
        "requirements": [
            "5+ years full-stack experience (React + Node.js or Python)",
            "Experience with AI/ML API integrations",
            "Strong system design and problem-solving skills",
        ],
        "company_website": "https://globalpathways.ai",
        "application_deadline": None,
        "poster_user_id": None,
        "posted_date": None,
    },
    {
        "id": -2, "title": "AI / ML Engineer", "company": "GlobalPathways",
        "team": "AI & Data", "location": "Remote", "type": "Full-time",
        "level": "Mid to Senior", "salary_range": None, "is_external": False,
        "description": "Design and improve the AI models that power our career pathway recommendations.",
        "responsibilities": [
            "Build and fine-tune LLM-based recommendation models",
            "Develop NLP pipelines for skill extraction",
            "Analyse pathway outcomes and improve model accuracy",
        ],
        "requirements": [
            "3+ years in ML/AI engineering (NLP experience preferred)",
            "Proficiency in Python, PyTorch or TensorFlow",
            "Experience with LLMs, embeddings, and RAG pipelines",
        ],
        "company_website": "https://globalpathways.ai",
        "application_deadline": None,
        "poster_user_id": None,
        "posted_date": None,
    },
    {
        "id": -3, "title": "Product Designer (UX/UI)", "company": "GlobalPathways",
        "team": "Design", "location": "Remote", "type": "Full-time",
        "level": "Mid-level", "salary_range": None, "is_external": False,
        "description": "Own the end-to-end design of the GlobalPathways experience.",
        "responsibilities": [
            "Design user flows, wireframes, and high-fidelity prototypes",
            "Conduct user research and usability testing",
            "Maintain and evolve the design system",
        ],
        "requirements": [
            "3+ years product design experience (B2C preferred)",
            "Proficiency in Figma and design systems",
            "Strong portfolio showcasing UX thinking",
        ],
        "company_website": "https://globalpathways.ai",
        "application_deadline": None,
        "poster_user_id": None,
        "posted_date": None,
    },
]


def list_jobs(db: Session) -> list:
    db_jobs = db.query(JobPosting).order_by(JobPosting.posted_date.desc()).all()
    # Merge: seed jobs first, then DB employer jobs
    return _SEED_JOBS + [_orm_to_dict(j) for j in db_jobs]


def _orm_to_dict(job: JobPosting) -> dict:
    return {
        "id": job.id,
        "poster_user_id": job.poster_user_id,
        "title": job.title,
        "company": job.company,
        "team": job.team,
        "location": job.location,
        "type": job.type,
        "level": job.level,
        "salary_range": job.salary_range,
        "description": job.description,
        "responsibilities": job.responsibilities or [],
        "requirements": job.requirements or [],
        "is_external": job.is_external,
        "company_website": job.company_website,
        "application_deadline": job.application_deadline,
        "posted_date": job.posted_date.isoformat() if job.posted_date else None,
    }


def create_job(db: Session, user_id: int, data: JobCreate) -> JobPosting:
    job = JobPosting(
        poster_user_id=user_id,
        title=data.title,
        company=data.company,
        team=data.team,
        location=data.location,
        type=data.type,
        level=data.level,
        salary_range=data.salary_range,
        description=data.description,
        responsibilities=data.responsibilities or [],
        requirements=data.requirements or [],
        is_external=True,
        company_website=data.company_website,
        application_deadline=data.application_deadline,
    )
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


def update_job(db: Session, user_id: int, job_id: int, data: JobUpdate) -> JobPosting:
    job = db.query(JobPosting).filter(JobPosting.id == job_id).first()
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    if job.poster_user_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not your job posting")
    for field, val in data.model_dump(exclude_none=True).items():
        setattr(job, field, val)
    db.commit()
    db.refresh(job)
    return job


def delete_job(db: Session, user_id: int, job_id: int) -> None:
    job = db.query(JobPosting).filter(JobPosting.id == job_id).first()
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    if job.poster_user_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not your job posting")
    db.delete(job)
    db.commit()
