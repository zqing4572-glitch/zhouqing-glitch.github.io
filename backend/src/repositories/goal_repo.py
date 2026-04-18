"""
目标 Repository
"""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from src.db.models import Goal
from typing import Optional


class GoalRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_user(self, user_id: str) -> list[Goal]:
        result = await self.session.execute(
            select(Goal)
            .where(Goal.user_id == user_id)
            .options(selectinload(Goal.children))
            .order_by(Goal.order)
        )
        return list(result.scalars().all())

    async def get_by_id(self, goal_id: str) -> Optional[Goal]:
        result = await self.session.execute(
            select(Goal)
            .where(Goal.id == goal_id)
            .options(selectinload(Goal.children))
        )
        return result.scalar_one_or_none()

    async def create(self, user_id: str, title: str, type_: str, parent_id: str | None = None) -> Goal:
        goal = Goal(user_id=user_id, title=title, type=type_, parent_id=parent_id)
        self.session.add(goal)
        await self.session.commit()
        await self.session.refresh(goal)
        return goal

    async def update(self, goal: Goal) -> Goal:
        await self.session.commit()
        await self.session.refresh(goal)
        return goal

    async def delete(self, goal: Goal):
        await self.session.delete(goal)
        await self.session.commit()
