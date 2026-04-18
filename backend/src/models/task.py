"""
任务相关 Pydantic 模型
"""

from pydantic import BaseModel
from datetime import datetime


class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    type: str = "optional"  # required, optional, fallback
    goal_id: str | None = None
    due_date: str | None = None
    due_time: str | None = None


class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    type: str | None = None
    status: str | None = None
    due_date: str | None = None
    due_time: str | None = None


class TaskResponse(BaseModel):
    id: str
    user_id: str
    goal_id: str | None = None
    title: str
    description: str | None = None
    type: str
    status: str
    pts: int
    source: str
    due_date: str | None = None
    due_time: str | None = None
    reschedule_count: int = 0
    completed_at: datetime | None = None
    created_at: datetime

    class Config:
        from_attributes = True


class TodayGenerateResponse(BaseModel):
    """今日三件事生成响应"""
    required: TaskResponse | None = None
    optional: TaskResponse | None = None
    fallback: TaskResponse | None = None
    ai_model: str
