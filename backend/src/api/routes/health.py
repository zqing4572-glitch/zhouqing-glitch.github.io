"""
健康检查接口
GET /api/health
"""

from datetime import datetime, timezone

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class HealthResponse(BaseModel):
    success: bool
    service: str
    timestamp: str


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """
    健康检查接口。
    用于确认后端服务是否正常运行。
    """
    return HealthResponse(
        success=True,
        service="ok",
        timestamp=datetime.now(timezone.utc).isoformat(),
    )
