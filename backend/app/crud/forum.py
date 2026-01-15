from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.crud.base import CRUDBase
from app.models.domain import ForumPost, ForumComment
from app.schemas.forum import ForumPostCreate, ForumPostBase, ForumCommentCreate, ForumCommentBase

class CRUDForumPost(CRUDBase[ForumPost, ForumPostCreate, ForumPostBase]): # UpdateSchema same as Base for now
     def get_multi_with_comments(self, db: Session, skip: int = 0, limit: int = 100) -> List[ForumPost]:
        # SQLAlchemy relationship loads comments lazily or eagerly depending on config.
        # Default lazy is fine for small scale, but eager loading is better for list views.
        # For simplicity, relying on lazy loading here or default relationship behavior.
        stmt = select(ForumPost).offset(skip).limit(limit).order_by(ForumPost.created_at.desc())
        return db.execute(stmt).scalars().all()

class CRUDForumComment(CRUDBase[ForumComment, ForumCommentCreate, ForumCommentBase]):
    def get_by_post(self, db: Session, post_id: int) -> List[ForumComment]:
        stmt = select(ForumComment).where(ForumComment.post_id == post_id).order_by(ForumComment.created_at.asc())
        return db.execute(stmt).scalars().all()

post = CRUDForumPost(ForumPost)
comment = CRUDForumComment(ForumComment)

