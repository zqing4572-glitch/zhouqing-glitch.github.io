"""
AI 调用日志 Repository
"""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.db.models import AIMLLog


class AIMLLogRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
        self,
        user_id: str,
        action: str,
        input_text: str,
        output_text: str | None = None,
        model: str = "qwen-max",
        tokens_used: int | None = None,
        error: str | None = None,
    ) -> AIMLLog:
        log = AIMLLog(
            user_id=user_id,
            action=action,
            input_text=input_text,
            output_text=output_text,
            model=model,
            tokens_used=tokens_used,
            error=error,
        )
        self.session.add(log)
        await self.session.commit()
        await self.session.refresh(log)
        return log
