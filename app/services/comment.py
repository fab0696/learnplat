from typing import Optional

from sqlalchemy.orm import Session

from app.models.comment import Comment
from app.repositories.comment import CommentRepository
from app.schemas.comment import CommentCreate, CommentUpdate


class CommentService:
    def __init__(self, db: Session):
        self.repo = CommentRepository(db)

    def create_comment(self, data: CommentCreate) -> Comment:
        return self.repo.create(data)

    def get_comments(self, skip: int = 0, limit: int = 100) -> list[Comment]:
        return self.repo.get_all(skip, limit)

    def get_comment(self, comment_id: int) -> Optional[Comment]:
        return self.repo.get_by_id(comment_id)

    def get_comments_by_post(self, post_id: int, skip: int = 0, limit: int = 100) -> list[Comment]:
        return self.repo.get_by_post_id(post_id, skip, limit)

    def update_comment(self, comment_id: int, data: CommentUpdate) -> Optional[Comment]:
        comment = self.repo.get_by_id(comment_id)
        if not comment:
            return None
        return self.repo.update(comment, data)

    def delete_comment(self, comment_id: int) -> bool:
        comment = self.repo.get_by_id(comment_id)
        if not comment:
            return False
        self.repo.delete(comment)
        return True
