from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from ..core.database import Base


class JobPosting(Base):
    __tablename__ = "job_postings"

    id = Column(Integer, primary_key=True, index=True)
    poster_user_id = Column(Integer, ForeignKey("users.id"), nullable=True, index=True)

    title = Column(String(300), nullable=False)
    company = Column(String(300), nullable=True)
    team = Column(String(200), nullable=True)
    location = Column(String(300), nullable=True)
    type = Column(String(100), default="Full-time")
    level = Column(String(100), nullable=True)
    salary_range = Column(String(200), nullable=True)
    description = Column(String(3000), nullable=True)
    responsibilities = Column(JSON, default=list, nullable=False, server_default="[]")
    requirements = Column(JSON, default=list, nullable=False, server_default="[]")
    is_external = Column(Boolean, default=True, nullable=False)
    company_website = Column(String(500), nullable=True)
    application_deadline = Column(String(50), nullable=True)
    posted_date = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    poster = relationship("User", back_populates="job_postings")


class JobApplication(Base):
    __tablename__ = "job_applications"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("job_postings.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    status = Column(String(50), default="pending")   # pending | reviewed | rejected | accepted
    cover_letter = Column(String(2000), nullable=True)
    resume_url = Column(String(500), nullable=True)  # resume used at time of application
    applied_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    job = relationship("JobPosting", backref="applications")
    applicant = relationship("User", backref="applications")

