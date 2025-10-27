from typing import Optional
from ..domain.entities import User
from ..domain.repositories import UserRepository


class CreateUserUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def execute(self, email: str, username: str, full_name: Optional[str] = None) -> User:
        # Check if user already exists
        existing_user = await self.user_repository.get_by_email(email)
        if existing_user:
            raise ValueError("User with this email already exists")
        
        existing_username = await self.user_repository.get_by_username(username)
        if existing_username:
            raise ValueError("Username already taken")

        # Create new user
        user = User(
            email=email,
            username=username,
            full_name=full_name,
            is_active=True,
            is_verified=False
        )
        
        return await self.user_repository.create(user)


class GetUserUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def execute(self, user_id: int) -> Optional[User]:
        return await self.user_repository.get_by_id(user_id)


class UpdateUserUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def execute(self, user: User) -> User:
        existing_user = await self.user_repository.get_by_id(user.id)
        if not existing_user:
            raise ValueError("User not found")
        
        return await self.user_repository.update(user)


class DeleteUserUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def execute(self, user_id: int) -> bool:
        existing_user = await self.user_repository.get_by_id(user_id)
        if not existing_user:
            raise ValueError("User not found")
        
        return await self.user_repository.delete(user_id)
