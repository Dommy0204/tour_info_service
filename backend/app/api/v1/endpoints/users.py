from typing import Any, List

from fastapi import APIRouter, Body, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session

from app.api import deps
from app.core.config import settings
from app.crud import crud_user
from app.models.user import User, UserRole
from app.schemas.user import User as UserSchema, UserCreate, UserRegister
from app.utils.captcha import verify_captcha

router = APIRouter()

@router.post("/", response_model=UserSchema)
def create_user(
    *,
    db: Session = Depends(deps.get_db),
    user_in: UserCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Create new user.
    """
    if current_user.role not in [UserRole.ADMIN, UserRole.SUPERUSER]:
        raise HTTPException(
            status_code=400, detail="The user doesn't have enough privileges"
        )
    
    if current_user.role == UserRole.ADMIN and user_in.role in [UserRole.ADMIN, UserRole.SUPERUSER]:
        raise HTTPException(
            status_code=403, detail="Admins cannot create Admins or Superusers"
        )

    # user = crud_user.user.get_by_email(db, email=user_in.email)
    # if user:
    #     raise HTTPException(
    #         status_code=400,
    #         detail="The user with this email already exists in the system.",
    #     )
    user = crud_user.user.create(db, obj_in=user_in)
    return user

@router.post("/register", response_model=UserSchema)
def register_user(
    *,
    db: Session = Depends(deps.get_db),
    user_in: UserRegister,
) -> Any:
    """
    Register a new normal user.
    """
    if not verify_captcha(user_in.captcha_token, user_in.captcha_answer):
        raise HTTPException(
            status_code=400,
            detail="Invalid captcha.",
        )

    user = crud_user.user.get_by_username(db, username=user_in.username)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exists.",
        )
    
    if user_in.email:
        # Allow duplicate emails
        pass
        # user = crud_user.user.get_by_email(db, email=user_in.email)
        # if user:
        #     raise HTTPException(
        #         status_code=400,
        #         detail="The user with this email already exists.",
        #     )
            
    if user_in.phone_number:
        user = crud_user.user.get_by_phone(db, phone_number=user_in.phone_number)
        if user:
             raise HTTPException(
                status_code=400,
                detail="The user with this phone number already exists.",
            )

    user_create = UserCreate(
        username=user_in.username,
        password=user_in.password,
        email=user_in.email,
        phone_number=user_in.phone_number,
        role=UserRole.USER,
        is_active=True
    )
    user = crud_user.user.create(db, obj_in=user_create)
    return user

@router.post("/request-membership", response_model=UserSchema)
def request_membership(
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Request to become a member.
    """
    if current_user.role in [UserRole.MEMBER, UserRole.ADMIN, UserRole.SUPERUSER]:
        raise HTTPException(status_code=400, detail="User is already a member or admin.")
    
    current_user.is_applicant = True
    db.commit()
    db.refresh(current_user)
    return current_user

@router.get("/me", response_model=UserSchema)
def read_user_me(
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Get current user.
    """
    return current_user
