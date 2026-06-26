from sqlalchemy import Column, Integer, String, DateTime, JSON, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from ..core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=True)   # null for OAuth users

    # Identity
    first_name = Column(String(100), nullable=True)
    last_name = Column(String(100), nullable=True)
    mobile = Column(String(20), nullable=True)
    country_code = Column(String(10), nullable=True)
    dob = Column(String(20), nullable=True)
    country = Column(String(100), nullable=True)
    current_status = Column(String(100), nullable=True)
    years_experience = Column(String(20), nullable=True)
    current_role = Column(String(200), nullable=True)

    # Email verification & password reset
    email_verified = Column(Boolean, default=False, nullable=False)
    verification_code = Column(String(6), nullable=True)   # 6-digit OTP
    verification_code_created = Column(DateTime(timezone=True), nullable=True)  # OTP creation time for expiry
    reset_code = Column(String(6), nullable=True)          # password-reset OTP
    reset_code_created = Column(DateTime(timezone=True), nullable=True)  # OTP creation time for expiry

    # Resume
    resume_url = Column(String(500), nullable=True)        # local path or cloud URL

    # Google OAuth
    google_id = Column(String(255), nullable=True, unique=True, index=True)
    avatar_url = Column(String(500), nullable=True)

    # Profile blobs (JSON)
    educational_details = Column(JSON, default=dict, nullable=False, server_default="{}")
    skills = Column(JSON, default=list, nullable=False, server_default="[]")
    preferred_countries = Column(JSON, default=list, nullable=False, server_default="[]")
    lifestyle = Column(JSON, default=list, nullable=False, server_default="[]")
    preferred_universities = Column(JSON, default=list, nullable=False, server_default="[]")
    priorities = Column(JSON, default=list, nullable=False, server_default="[]")

    # Preferences
    prefer_work_or_study = Column(String(100), nullable=True)
    financial_goals = Column(String(200), nullable=True)
    loan_capacity = Column(String(100), nullable=True)
    financial_status = Column(String(100), nullable=True)
    time_availability = Column(String(100), nullable=True)
    risk_tolerance = Column(Integer, default=5)
    work_life_balance = Column(Integer, default=5)
    preferred_career = Column(String(200), nullable=True)
    open_to_other_countries = Column(String(100), nullable=True)

    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    saved_pathways = relationship(
        "SavedPathway", back_populates="user", cascade="all, delete-orphan"
    )
    job_postings = relationship(
        "JobPosting", back_populates="poster", cascade="all, delete-orphan"
    )
