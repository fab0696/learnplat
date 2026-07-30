from typing import Optional

from sqlalchemy.orm import Session

from app.models.post import Post
from app.schemas.post import PostCreate, PostUpdate


class PostRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, data: PostCreate) -> Post:
        post = Post(**data.model_dump())
        self.db.add(post)
        self.db.commit()
        self.db.refresh(post)
        return post

    def get_all(self, skip: int = 0, limit: int = 100) -> list[Post]:
        return self.db.query(Post).offset(skip).limit(limit).all()

    def get_by_id(self, post_id: int) -> Optional[Post]:
        return self.db.query(Post).filter(Post.id == post_id).first()

    def get_by_user_id(self, user_id: int, skip: int = 0, limit: int = 100) -> list[Post]:
        return self.db.query(Post).filter(Post.user_id == user_id).offset(skip).limit(limit).all()

    def update(self, post: Post, data: PostUpdate) -> Post:
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(post, key, value)
        self.db.commit()
        self.db.refresh(post)
        return post

    def delete(self, post: Post) -> None:
        self.db.delete(post)
        self.db.commit()
