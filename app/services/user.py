from typing import Optional

from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.user import UserRepository
from app.schemas.user import UserCreate, UserUpdate


class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def create_user(self, data: UserCreate) -> User:
        return self.repo.create(data)

    def get_users(self, skip: int = 0, limit: int = 100) -> list[User]:
        return self.repo.get_all(skip, limit)

    def get_user(self, user_id: int) -> Optional[User]:
        return self.repo.get_by_id(user_id)

    def update_user(self, user_id: int, data: UserUpdate) -> Optional[User]:
        user = self.repo.get_by_id(user_id)
        if not user:
            return None
        return self.repo.update(user, data)

    def delete_user(self, user_id: int) -> bool:
        user = self.repo.get_by_id(user_id)
        if not user:
            return False
        self.repo.delete(user)
        return True
