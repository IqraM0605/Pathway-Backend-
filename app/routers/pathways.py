from typing import List, Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..core.security import get_current_user, get_optional_user
from ..models.user import User
from ..schemas.pathway import (
    PredictRequest, PredictResponse,
    SavePathwayRequest, SavedPathwayResponse,
)
from ..services import pathway_service

router = APIRouter(prefix="/pathways", tags=["Pathways"])


@router.post("/predict", response_model=PredictResponse)
def predict(
    payload: PredictRequest,
    # Optional auth — existing frontend calls with no token still work
    current_user: Optional[User] = Depends(get_optional_user),
):
    """
    Run ML pathway prediction.
    Auth is OPTIONAL so the existing frontend onboarding flow is not broken.
    If a logged-in user calls this, their saved profile data could be merged
    in a future enhancement.
    """
    result = pathway_service.run_prediction(payload.model_dump())
    return result


# ── Saved pathways (auth required) ───────────────────────────────────────────

@router.get("/saved", response_model=List[SavedPathwayResponse])
def list_saved(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return pathway_service.get_saved_pathways(db, current_user.id)


@router.post("/save", response_model=SavedPathwayResponse, status_code=201)
def save_pathway(
    data: SavePathwayRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return pathway_service.save_pathway(db, current_user.id, data)


@router.delete("/saved/{pathway_id}", status_code=204)
def delete_saved(
    pathway_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pathway_service.delete_pathway(db, current_user.id, pathway_id)
