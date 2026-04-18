"""
积分与成就相关 Pydantic 模型
"""

from pydantic import BaseModel
from datetime import datetime


class RewardResponse(BaseModel):
    id: str
    name: str
    description: str | None = None
    pts_cost: int
    type: str
    icon: str
    rarity: str  # common, rare, epic, legend

    class Config:
        from_attributes = True


class UserPointsResponse(BaseModel):
    user_id: str
    points: int
    total_earned: int
    total_spent: int


class ExchangeRequest(BaseModel):
    reward_id: str
