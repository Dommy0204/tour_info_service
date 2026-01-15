from typing import Optional
from pydantic import BaseModel
from app.models.user import UserRole

# Shared properties
class UserBase(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    phone_number: Optional[str] = None
    is_active: Optional[bool] = True
    role: UserRole = UserRole.USER

# Properties to receive via API on creation
class UserCreate(UserBase):
    username: str
    password: str
    email: Optional[str] = None
    phone_number: Optional[str] = None

# Properties to receive via API on public registration
class UserRegister(BaseModel):
    username: str
    password: str
    email: Optional[str] = None
    phone_number: Optional[str] = None
    captcha_answer: str
    captcha_token: str

# Properties to receive via API on update
class UserUpdate(UserBase):
    password: Optional[str] = None

class UserInDBBase(UserBase):
    id: Optional[int] = None
    is_applicant: bool = False
    
    class Config:
        from_attributes = True

# Additional properties to return via API
class User(UserInDBBase):
    pass

# Additional properties stored in DB
class UserInDB(UserInDBBase):
    hashed_password: str
