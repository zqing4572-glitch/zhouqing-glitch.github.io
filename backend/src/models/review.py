"""
复盘相关 Pydantic 模型
"""

from pydantic import BaseModel


class ReviewGenerateRequest(BaseModel):
    type: str  # weekly, monthly, quarterly
    week: int | None = None
    month: int | None = None


class ReviewGenerateResponse(BaseModel):
    type: str
    period: str
    completion_rate: float
    highlights: list[str]
    improvements: list[str]
    suggestions: list[str]
    summary: str
    ai_model: str
