"""
目标相关 Pydantic 模型
"""

from pydantic import BaseModel, ConfigDict
from datetime import datetime


class GoalCreate(BaseModel):
    title: str
    description: str | None = None
    type: str  # annual, quarterly, monthly
    parent_id: str | None = None


class GoalUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    progress: int | None = None
    status: str | None = None


class GoalChildResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    progress: int
    status: str
    type: str


class GoalResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    user_id: str
    title: str
    description: str | None = None
    type: str
    progress: int
    status: str
    parent_id: str | None = None
    order: int
    created_at: datetime
    children: list[GoalChildResponse] = []
