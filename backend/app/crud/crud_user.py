from typing import Optional, Union, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import select, or_

from app.core.security import get_password_hash, verify_password
from app.crud.base import CRUDBase
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate

class CRUDUser(CRUDBase[User, UserCreate, UserUpdate]):
    def get_by_email(self, db: Session, *, email: str) -> Optional[User]:
        stmt = select(User).where(User.email == email)
        return db.execute(stmt).scalars().first()

    def get_by_username(self, db: Session, *, username: str) -> Optional[User]:
        stmt = select(User).where(User.username == username)
        return db.execute(stmt).scalars().first()
    
    def get_by_phone(self, db: Session, *, phone_number: str) -> Optional[User]:
        stmt = select(User).where(User.phone_number == phone_number)
        return db.execute(stmt).scalars().first()

    def create(self, db: Session, *, obj_in: UserCreate) -> User:
        db_obj = User(
            email=obj_in.email,
            phone_number=obj_in.phone_number,
            hashed_password=get_password_hash(obj_in.password),
            username=obj_in.username,
            role=obj_in.role,
            is_active=obj_in.is_active,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def authenticate(self, db: Session, *, username: str, password: str) -> Optional[User]:
        # Allow login by username or email
        stmt = select(User).where(
            or_(
                User.username == username,
                User.email == username
            )
        )
        user = db.execute(stmt).scalars().first()
        
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

user = CRUDUser(User)
