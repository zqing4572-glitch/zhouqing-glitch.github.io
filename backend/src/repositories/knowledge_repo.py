"""
知识库 Repository
"""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.db.models import KnowledgeItem
from typing import Optional


class KnowledgeRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_user(self, user_id: str) -> list[KnowledgeItem]:
        result = await self.session.execute(
            select(KnowledgeItem)
            .where(KnowledgeItem.user_id == user_id)
            .order_by(KnowledgeItem.created_at.desc())
        )
        return list(result.scalars().all())

    async def get_by_id(self, item_id: str) -> Optional[KnowledgeItem]:
        result = await self.session.execute(
            select(KnowledgeItem).where(KnowledgeItem.id == item_id)
        )
        return result.scalar_one_or_none()

    async def create(
        self,
        user_id: str,
        title: str,
        source: str = "manual",
        content: str | None = None,
        summary: str | None = None,
        source_url: str | None = None,
        tags: list | None = None,
    ) -> KnowledgeItem:
        item = KnowledgeItem(
            user_id=user_id,
            title=title,
            source=source,
            content=content,
            summary=summary,
            source_url=source_url,
            tags=tags or [],
        )
        self.session.add(item)
        await self.session.commit()
        await self.session.refresh(item)
        return item

    async def delete(self, item: KnowledgeItem):
        await self.session.delete(item)
        await self.session.commit()

    async def update(self, item: KnowledgeItem):
        await self.session.commit()
        await self.session.refresh(item)
        return item
