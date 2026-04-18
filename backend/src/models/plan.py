"""
计划相关 Pydantic 模型
"""

from pydantic import BaseModel
from datetime import datetime


class PlanGenerateRequest(BaseModel):
    type: str  # weekly, monthly
    week: int | None = None
    month: int | None = None


class PlanItem(BaseModel):
    title: str
    date: str
    day: str


class PlanGenerateResponse(BaseModel):
    type: str
    items: list[PlanItem]
    summary: str | None = None
    ai_model: str
