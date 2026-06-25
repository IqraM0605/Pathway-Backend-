from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from ..core.database import Base


class SavedPathway(Base):
    __tablename__ = "saved_pathways"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)

    rank = Column(Integer, nullable=False)
    category = Column(String(100), nullable=False)
    type = Column(String(200), nullable=True)
    country = Column(String(100), nullable=False)
    role = Column(String(200), nullable=False)
    university = Column(String(200), nullable=True)
    match_score = Column(Integer, nullable=True)
    tag = Column(String(100), nullable=True)
    tag_color = Column(String(50), nullable=True)
    summary = Column(String(2000), nullable=True)
    financials = Column(JSON, default=dict, nullable=False, server_default="{}")
    lifestyle_data = Column(JSON, default=dict, nullable=False, server_default="{}")
    alternatives = Column(JSON, default=list, nullable=False, server_default="[]")
    future_path = Column(JSON, nullable=True)

    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="saved_pathways")
