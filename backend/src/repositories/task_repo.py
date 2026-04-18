"""
任务 Repository
"""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.db.models import Task
from typing import Optional


class TaskRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_user(self, user_id: str, status: str | None = None) -> list[Task]:
        query = select(Task).where(Task.user_id == user_id)
        if status:
            query = query.where(Task.status == status)
        result = await self.session.execute(query.order_by(Task.created_at.desc()))
        return list(result.scalars().all())

    async def get_by_id(self, task_id: str) -> Optional[Task]:
        result = await self.session.execute(select(Task).where(Task.id == task_id))
        return result.scalar_one_or_none()

    async def create(self, user_id: str, title: str, type_: str = "optional", **kwargs) -> Task:
        task = Task(user_id=user_id, title=title, type=type_, **kwargs)
        self.session.add(task)
        await self.session.commit()
        await self.session.refresh(task)
        return task

    async def update(self, task: Task) -> Task:
        await self.session.commit()
        await self.session.refresh(task)
        return task

    async def delete(self, task: Task):
        await self.session.delete(task)
        await self.session.commit()
