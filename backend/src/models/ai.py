"""
AI 相关 Pydantic 模型
"""

from pydantic import BaseModel


class GoalBreakdownRequest(BaseModel):
    """AI 目标拆解请求"""
    goal_id: str


class SubGoalItem(BaseModel):
    """子目标项"""
    title: str
    type: str  # quarterly, monthly
    order: int


class GoalBreakdownResponse(BaseModel):
    """AI 目标拆解响应"""
    goal_id: str
    sub_goals: list[SubGoalItem]
    ai_model: str
    tokens_used: int | None = None
