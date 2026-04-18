"""
计划路由 — 周/月计划生成
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.plan import PlanGenerateResponse, PlanItem
from src.repositories.goal_repo import GoalRepository
from src.repositories.task_repo import TaskRepository
from src.repositories.aiml_log_repo import AIMLLogRepository
from src.services.ai_service import generate_weekly_plan, generate_monthly_plan
from src.db.session import get_session
from src.api.deps import get_user_id

router = APIRouter()


@router.post("/plans/generate", response_model=PlanGenerateResponse)
async def generate_plan(
    plan_type: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """AI 生成周/月计划。plan_type: "weekly" 或 "monthly" """
    goal_repo = GoalRepository(session)
    goals = await goal_repo.get_by_user(user_id)
    goal_titles = [g.title for g in goals]

    if plan_type == "weekly":
        items = await generate_weekly_plan(goal_titles)
    elif plan_type == "monthly":
        items = await generate_monthly_plan(goal_titles)
    else:
        items = []

    log_repo = AIMLLogRepository(session)
    await log_repo.create(
        user_id=user_id,
        action=f"plan_generate_{plan_type}",
        input_text=f"goals={goal_titles}",
        output_text=str(items) if items else None,
    )

    task_repo = TaskRepository(session)
    for item_data in (items or [])[:7]:
        title = item_data.get("title", "")
        if title:
            await task_repo.create(user_id, title, "optional")

    plan_items = [
        PlanItem(title=i.get("title", ""), date=i.get("date", ""), day=i.get("day", ""))
        for i in (items or [])
    ]

    return PlanGenerateResponse(
        type=plan_type,
        items=plan_items,
        summary=f"已生成 {len(plan_items)} 条计划",
        ai_model="qwen-max",
    )
