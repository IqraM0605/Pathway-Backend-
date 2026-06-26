from typing import List

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from ..models.pathway import SavedPathway
from ..schemas.pathway import SavePathwayRequest
from .llama_service import get_recommendation


def run_prediction(payload: dict) -> dict:

    recommendation = get_recommendation(payload)

    return {
        "success": True,
        "confidence": "98%",
        "mainDecision": "GlobalPathways AI Recommendation",
        "results": [
            {
                "summary": recommendation
            }
        ]
    }


def get_saved_pathways(db: Session, user_id: int) -> List[SavedPathway]:
    return (
        db.query(SavedPathway)
        .filter(SavedPathway.user_id == user_id)
        .order_by(SavedPathway.created_at.desc())
        .all()
    )


def save_pathway(db: Session, user_id: int, data: SavePathwayRequest) -> SavedPathway:
    pathway = SavedPathway(
        user_id=user_id,
        rank=data.rank,
        category=data.category,
        type=data.type,
        country=data.country,
        role=data.role,
        university=data.university,
        match_score=data.match_score,
        tag=data.tag,
        tag_color=data.tag_color,
        summary=data.summary,
        financials=data.financials or {},
        lifestyle_data=data.lifestyle or {},
        alternatives=data.alternatives or [],
        future_path=data.future_path,
    )
    db.add(pathway)
    db.commit()
    db.refresh(pathway)
    return pathway


def delete_pathway(db: Session, user_id: int, pathway_id: int) -> None:
    pathway = (
        db.query(SavedPathway)
        .filter(
            SavedPathway.id == pathway_id,
            SavedPathway.user_id == user_id
        )
        .first()
    )

    if not pathway:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pathway not found"
        )

    db.delete(pathway)
    db.commit()