from typing import Optional

from sqlalchemy.orm import Session

from app.models.comment import Comment
from app.schemas.comment import CommentCreate, CommentUpdate


class CommentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, data: CommentCreate) -> Comment:
        comment = Comment(**data.model_dump())
        self.db.add(comment)
        self.db.commit()
        self.db.refresh(comment)
        return comment

    def get_all(self, skip: int = 0, limit: int = 100) -> list[Comment]:
        return self.db.query(Comment).offset(skip).limit(limit).all()

    def get_by_id(self, comment_id: int) -> Optional[Comment]:
        return self.db.query(Comment).filter(Comment.id == comment_id).first()

    def get_by_post_id(self, post_id: int, skip: int = 0, limit: int = 100) -> list[Comment]:
        return self.db.query(Comment).filter(Comment.post_id == post_id).offset(skip).limit(limit).all()

    def update(self, comment: Comment, data: CommentUpdate) -> Comment:
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(comment, key, value)
        self.db.commit()
        self.db.refresh(comment)
        return comment

    def delete(self, comment: Comment) -> None:
        self.db.delete(comment)
        self.db.commit()
