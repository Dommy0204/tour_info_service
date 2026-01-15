import enum
from sqlalchemy import String, Boolean, Enum
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base_class import Base

class UserRole(str, enum.Enum):
    USER = "user"          # 普通用户
    MEMBER = "member"      # 会员用户
    COMPANY = "company"    # 企业用户
    ADMIN = "admin"        # 管理员
    SUPERUSER = "superuser" # 超级管理员

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=False, index=True, nullable=True)
    phone_number: Mapped[str] = mapped_column(String(20), unique=True, index=True, nullable=True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), default=UserRole.USER, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), default=True)
    is_applicant: Mapped[bool] = mapped_column(Boolean(), default=False) # For member application
