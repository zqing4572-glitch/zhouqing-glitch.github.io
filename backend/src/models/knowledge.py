"""
知识库相关 Pydantic 模型
"""

from pydantic import BaseModel
from datetime import datetime


class KnowledgeCreateRequest(BaseModel):
    title: str
    source: str | None = "manual"
    content: str | None = None
    summary: str | None = None
    source_url: str | None = None
    tags: list[str] = []


class KnowledgeItemResponse(BaseModel):
    id: str
    user_id: str
    title: str
    content: str | None = None
    summary: str | None = None
    source: str
    source_url: str | None = None
    tags: list[str] = []
    created_at: datetime

    class Config:
        from_attributes = True
