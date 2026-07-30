from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.post import PostResponse
from app.schemas.comment import CommentResponse
from app.services.post import PostService
from app.services.comment import CommentService

router = APIRouter(tags=["Extra"])


@router.get("/users/{user_id}/posts", response_model=list[PostResponse])
def list_posts_by_user(user_id: int, skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=200), db: Session = Depends(get_db)):
    service = PostService(db)
    return service.get_posts_by_user(user_id, skip, limit)


@router.get("/posts/{post_id}/comments", response_model=list[CommentResponse])
def list_comments_by_post(post_id: int, skip: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=200), db: Session = Depends(get_db)):
    service = CommentService(db)
    return service.get_comments_by_post(post_id, skip, limit)
