"""
目标路由
"""

import json
import os
from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.goal import GoalCreate, GoalUpdate, GoalResponse
from src.repositories.goal_repo import GoalRepository
from src.repositories.aiml_log_repo import AIMLLogRepository
from src.services.ai_service import get_ai_service
from src.db.session import get_session
from src.api.deps import get_user_id

router = APIRouter()


def _goal_with_children(goal) -> dict:
    """将 Goal ORM 对象转换为字典，包含预加载的 children"""
    result = {
        "id": goal.id,
        "user_id": goal.user_id,
        "title": goal.title,
        "description": goal.description,
        "type": goal.type,
        "progress": goal.progress,
        "status": goal.status,
        "parent_id": goal.parent_id,
        "order": goal.order,
        "created_at": goal.created_at,
        "children": [
            {
                "id": c.id,
                "title": c.title,
                "progress": c.progress,
                "status": c.status,
                "type": c.type,
            }
            for c in (goal.children or [])
        ],
    }
    return result


@router.get("/goals", response_model=list[GoalResponse])
async def list_goals(
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """获取用户的所有目标"""
    repo = GoalRepository(session)
    goals = await repo.get_by_user(user_id)
    return [_goal_with_children(g) for g in goals]


@router.post("/goals", response_model=GoalResponse)
async def create_goal(
    req: GoalCreate,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """创建新目标"""
    repo = GoalRepository(session)
    goal = await repo.create(user_id, req.title, req.type, req.parent_id)
    return _goal_with_children(goal)


@router.get("/goals/{goal_id}", response_model=GoalResponse)
async def get_goal(
    goal_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """获取单个目标"""
    repo = GoalRepository(session)
    goal = await repo.get_by_id(goal_id)
    if not goal or goal.user_id != user_id:
        raise HTTPException(status_code=404, detail="目标不存在")
    return _goal_with_children(goal)


@router.patch("/goals/{goal_id}", response_model=GoalResponse)
async def update_goal(
    goal_id: str,
    req: GoalUpdate,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """更新目标"""
    repo = GoalRepository(session)
    goal = await repo.get_by_id(goal_id)
    if not goal or goal.user_id != user_id:
        raise HTTPException(status_code=404, detail="目标不存在")
    if req.title is not None:
        goal.title = req.title
    if req.description is not None:
        goal.description = req.description
    if req.progress is not None:
        goal.progress = req.progress
    if req.status is not None:
        goal.status = req.status
    await repo.update(goal)
    return _goal_with_children(goal)


@router.delete("/goals/{goal_id}")
async def delete_goal(
    goal_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """删除目标"""
    repo = GoalRepository(session)
    goal = await repo.get_by_id(goal_id)
    if not goal or goal.user_id != user_id:
        raise HTTPException(status_code=404, detail="目标不存在")
    await repo.delete(goal)
    return {"message": "删除成功"}


@router.post("/goals/{goal_id}/breakdown")
async def breakdown_goal(
    goal_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """AI 目标拆解"""
    repo = GoalRepository(session)
    goal = await repo.get_by_id(goal_id)
    if not goal or goal.user_id != user_id:
        raise HTTPException(status_code=404, detail="目标不存在")

    api_key = os.getenv("DASHSCOPE_API_KEY", "")
    ai = get_ai_service(api_key=api_key)
    result = await ai.breakdown_goal(goal.title, goal.type)

    sub_goals_data = result.get("sub_goals", [])
    if not sub_goals_data:
        raise HTTPException(status_code=502, detail="AI 拆解失败，请检查 DASHSCOPE_API_KEY 是否有效")

    log_repo = AIMLLogRepository(session)
    await log_repo.create(
        user_id=user_id,
        action="goal_breakdown",
        input_text=f"goal={goal.title}, type={goal.type}",
        output_text=json.dumps(result, ensure_ascii=False) if result else None,
    )

    sub_goals_data = result.get("sub_goals", [])
    created_sub_goals = []
    for item in sub_goals_data:
        sub = await repo.create(user_id, item["title"], type_=item["type"], parent_id=goal_id)
        created_sub_goals.append({
            "id": sub.id,
            "title": sub.title,
            "progress": sub.progress,
            "status": sub.status,
            "type": sub.type,
        })

    return {
        "goal_id": goal_id,
        "sub_goals": created_sub_goals,
        "ai_model": ai.model,
    }
