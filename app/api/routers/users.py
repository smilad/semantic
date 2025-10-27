from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from ..schemas import UserCreate, UserResponse, UserUpdate
from ..dependencies import get_user_repository
from ...use_cases.user_use_cases import (
    CreateUserUseCase,
    GetUserUseCase,
    UpdateUserUseCase,
    DeleteUserUseCase
)
from ...domain.repositories import UserRepository

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    user_repo: UserRepository = Depends(get_user_repository)
):
    """Create a new user"""
    try:
        use_case = CreateUserUseCase(user_repo)
        user = await use_case.execute(
            email=user_data.email,
            username=user_data.username,
            full_name=user_data.full_name
        )
        return user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    user_repo: UserRepository = Depends(get_user_repository)
):
    """Get user by ID"""
    use_case = GetUserUseCase(user_repo)
    user = await use_case.execute(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int,
    user_data: UserUpdate,
    user_repo: UserRepository = Depends(get_user_repository)
):
    """Update user"""
    try:
        # Get existing user
        get_use_case = GetUserUseCase(user_repo)
        existing_user = await get_use_case.execute(user_id)
        if not existing_user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Update user data
        update_data = user_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(existing_user, field, value)
        
        # Save updated user
        update_use_case = UpdateUserUseCase(user_repo)
        updated_user = await update_use_case.execute(existing_user)
        return updated_user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    user_repo: UserRepository = Depends(get_user_repository)
):
    """Delete user"""
    try:
        use_case = DeleteUserUseCase(user_repo)
        success = await use_case.execute(user_id)
        if not success:
            raise HTTPException(status_code=404, detail="User not found")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[UserResponse])
async def list_users(
    skip: int = 0,
    limit: int = 100,
    user_repo: UserRepository = Depends(get_user_repository)
):
    """List all users"""
    users = await user_repo.list(skip=skip, limit=limit)
    return users
