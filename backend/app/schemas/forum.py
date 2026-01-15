from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel
from app.schemas.user import User

# --- Forum ---
class ForumCommentBase(BaseModel):
    content: str

class ForumCommentCreate(ForumCommentBase):
    pass

class ForumComment(ForumCommentBase):
    id: int
    post_id: int
    author_id: int
    created_at: datetime
    # We might want to include author info
    # author: User 
    class Config:
        from_attributes = True

class ForumPostBase(BaseModel):
    title: str
    content: str

class ForumPostCreate(ForumPostBase):
    pass

class ForumPost(ForumPostBase):
    id: int
    author_id: int
    created_at: datetime
    comments: List[ForumComment] = []
    class Config:
        from_attributes = True

