from typing import Optional

from sqlalchemy.orm import Session

from app.models.post import Post
from app.repositories.post import PostRepository
from app.schemas.post import PostCreate, PostUpdate


class PostService:
    def __init__(self, db: Session):
        self.repo = PostRepository(db)

    def create_post(self, data: PostCreate) -> Post:
        return self.repo.create(data)

    def get_posts(self, skip: int = 0, limit: int = 100) -> list[Post]:
        return self.repo.get_all(skip, limit)

    def get_post(self, post_id: int) -> Optional[Post]:
        return self.repo.get_by_id(post_id)

    def get_posts_by_user(self, user_id: int, skip: int = 0, limit: int = 100) -> list[Post]:
        return self.repo.get_by_user_id(user_id, skip, limit)

    def update_post(self, post_id: int, data: PostUpdate) -> Optional[Post]:
        post = self.repo.get_by_id(post_id)
        if not post:
            return None
        return self.repo.update(post, data)

    def delete_post(self, post_id: int) -> bool:
        post = self.repo.get_by_id(post_id)
        if not post:
            return False
        self.repo.delete(post)
        return True
