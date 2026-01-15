from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.api import deps
from app.crud import crud_user, domain as crud_domain
from app.schemas import user as user_schemas, domain as domain_schemas
from app.models.user import User, UserRole
from app.models.domain import TourRoute, ScenicSpot

router = APIRouter()

# --- User Management ---
@router.get("/users", response_model=List[user_schemas.User])
def read_users(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    return crud_user.user.get_multi(db, skip=skip, limit=limit)

@router.put("/users/{user_id}/role", response_model=user_schemas.User)
def update_user_role(
    user_id: int,
    role: UserRole,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    user = crud_user.user.get(db, id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.role = role
    db.commit()
    db.refresh(user)
    return user

@router.get("/applicants", response_model=List[user_schemas.User])
def read_applicants(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Get list of users requesting membership.
    """
    # Assuming crude implementation since we didn't add filter to crud_user
    # Better: Add get_applicants to crud_user. Here we do ad-hoc query for simplicity
    return db.query(User).filter(User.is_applicant == True).offset(skip).limit(limit).all()

@router.post("/applicants/{user_id}/approve", response_model=user_schemas.User)
def approve_applicant(
    user_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Approve membership application.
    """
    user = crud_user.user.get(db, id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.role = UserRole.MEMBER
    user.is_applicant = False
    db.commit()
    db.refresh(user)
    return user

# --- Statistics ---
class StatsResponse(BaseModel):
    hot_routes: List[domain_schemas.TourRoute]
    hot_spots: List[domain_schemas.ScenicSpot]
    user_count: int

@router.get("/stats", response_model=StatsResponse)
def read_stats(
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    # Hot routes (by view count)
    hot_routes = db.query(TourRoute).order_by(TourRoute.view_count.desc()).limit(5).all()
    # Hot spots (by view count)
    hot_spots = db.query(ScenicSpot).order_by(ScenicSpot.view_count.desc()).limit(5).all()
    
    return {
        "hot_routes": hot_routes,
        "hot_spots": hot_spots,
        "user_count": db.query(User).count()
    }

