"""
积分与成就路由
"""

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.reward import RewardResponse, UserPointsResponse, ExchangeRequest
from src.db.session import get_session
from src.api.deps import get_user_id

router = APIRouter()


@router.get("/rewards/balance", response_model=UserPointsResponse)
async def get_balance(
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    from sqlalchemy import select
    from src.db.models import User
    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return UserPointsResponse(
        user_id=user.id,
        points=user.points,
        total_earned=user.points,
        total_spent=0,
    )


@router.get("/rewards/shop", response_model=list[RewardResponse])
async def list_rewards(
    _user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    from sqlalchemy import select
    from src.db.models import Reward
    result = await session.execute(select(Reward))
    return list(result.scalars().all())


@router.post("/rewards/exchange")
async def exchange_reward(
    req: ExchangeRequest,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    from sqlalchemy import select
    from src.db.models import Reward, UserReward
    result = await session.execute(select(Reward).where(Reward.id == req.reward_id))
    reward = result.scalar_one_or_none()
    if not reward:
        raise HTTPException(status_code=404, detail="奖励不存在")
    user_reward = UserReward(user_id=user_id, reward_id=req.reward_id)
    session.add(user_reward)
    await session.commit()
    return {"message": f"恭喜获得「{reward.name}」"}
