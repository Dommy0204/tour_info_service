from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api import deps
from app.crud import forum as crud_forum
from app.schemas import forum as schemas
from app.models.user import User, UserRole

router = APIRouter()

@router.get("/posts", response_model=List[schemas.ForumPost])
def read_posts(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
) -> Any:
    return crud_forum.post.get_multi_with_comments(db, skip=skip, limit=limit)

@router.post("/posts", response_model=schemas.ForumPost)
def create_post(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.ForumPostCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    # Only members can post? Docs say "仅会员可发布，非会员提示注册会员". 
    # Let's assume UserRole.MEMBER is required.
    if current_user.role != UserRole.MEMBER and current_user.role != UserRole.SUPERUSER and current_user.role != UserRole.ADMIN:
         raise HTTPException(status_code=403, detail="Only members can post. Please upgrade to member.")
         
    # Manual creation to handle author_id
    db_obj = crud_forum.ForumPost(
        title=item_in.title,
        content=item_in.content,
        author_id=current_user.id
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

@router.post("/posts/{post_id}/comments", response_model=schemas.ForumComment)
def create_comment(
    *,
    db: Session = Depends(deps.get_db),
    post_id: int,
    item_in: schemas.ForumCommentCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    # Docs say "其它游客对信息能够回复", implying any user can reply? Or also members?
    # Let's allow any logged in user to reply for now, or restrict to MEMBER if strict interpretation.
    # "非会员提示注册会员" might apply to whole forum function. Let's stick to MEMBER.
    if current_user.role != UserRole.MEMBER and current_user.role != UserRole.SUPERUSER and current_user.role != UserRole.ADMIN:
         raise HTTPException(status_code=403, detail="Only members can comment.")

    db_obj = crud_forum.ForumComment(
        content=item_in.content,
        post_id=post_id,
        author_id=current_user.id
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

