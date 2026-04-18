"""
用户路由
"""

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.user import UserProfile, UpdateProfileRequest
from src.repositories.user_repo import UserRepository
from src.db.session import get_session
from src.api.deps import get_user_id

router = APIRouter()


@router.get("/users/me", response_model=UserProfile)
async def get_me(
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """获取当前用户信息"""
    repo = UserRepository(session)
    user = await repo.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return user


@router.patch("/users/me", response_model=UserProfile)
async def update_me(
    req: UpdateProfileRequest,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """更新当前用户信息"""
    repo = UserRepository(session)
    user = await repo.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    if req.nickname is not None:
        user.nickname = req.nickname
    if req.avatar is not None:
        user.avatar = req.avatar
    if req.role is not None:
        user.role = req.role
    if req.profile_complete is not None:
        user.profile_complete = req.profile_complete
    await repo.update(user)
    return user
