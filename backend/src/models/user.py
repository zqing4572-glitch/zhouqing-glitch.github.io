"""
用户相关 Pydantic 模型
"""

from pydantic import BaseModel
from datetime import datetime


class UserProfile(BaseModel):
    id: str
    phone: str
    nickname: str
    avatar: str | None = None
    is_pro: bool = False
    role: str = "growth"
    profile_complete: bool = False
    points: int = 0
    streak_days: int = 0
    active_days: int = 0
    created_at: datetime

    class Config:
        from_attributes = True


class UpdateProfileRequest(BaseModel):
    nickname: str | None = None
    avatar: str | None = None
    role: str | None = None
    profile_complete: bool | None = None
