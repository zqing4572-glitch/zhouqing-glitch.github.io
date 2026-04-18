"""
任务路由
"""

import os
from datetime import datetime
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.task import TaskCreate, TaskUpdate, TaskResponse, TodayGenerateResponse
from src.repositories.task_repo import TaskRepository
from src.repositories.goal_repo import GoalRepository
from src.repositories.aiml_log_repo import AIMLLogRepository
from src.services.ai_service import get_ai_service
from src.db.session import get_session
from src.api.deps import get_user_id

router = APIRouter()

RESCHEDULE_THRESHOLD = 3  # 延期 3 次触发清债


@router.get("/tasks", response_model=list[TaskResponse])
async def list_tasks(
    status: str | None = Query(None),
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """获取用户任务列表"""
    repo = TaskRepository(session)
    tasks = await repo.get_by_user(user_id, status)
    return tasks


@router.post("/tasks", response_model=TaskResponse)
async def create_task(
    req: TaskCreate,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """创建新任务"""
    repo = TaskRepository(session)
    task = await repo.create(
        user_id,
        req.title,
        req.type,
        goal_id=req.goal_id,
        due_date=req.due_date,
        due_time=req.due_time,
    )
    return task


@router.get("/tasks/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """获取单个任务"""
    repo = TaskRepository(session)
    task = await repo.get_by_id(task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(status_code=404, detail="任务不存在")
    return task


@router.patch("/tasks/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: str,
    req: TaskUpdate,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """更新任务"""
    repo = TaskRepository(session)
    task = await repo.get_by_id(task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(status_code=404, detail="任务不存在")
    if req.title is not None:
        task.title = req.title
    if req.description is not None:
        task.description = req.description
    if req.type is not None:
        task.type = req.type
    if req.status is not None:
        task.status = req.status
        if req.status == "done":
            task.completed_at = datetime.utcnow()
    if req.due_date is not None:
        task.due_date = req.due_date
    if req.due_time is not None:
        task.due_time = req.due_time
    await repo.update(task)
    return task


@router.post("/tasks/{task_id}/complete", response_model=TaskResponse)
async def complete_task(
    task_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """完成任务"""
    repo = TaskRepository(session)
    task = await repo.get_by_id(task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(status_code=404, detail="任务不存在")
    task.status = "done"
    task.completed_at = datetime.utcnow()
    await repo.update(task)
    return task


@router.post("/tasks/{task_id}/reschedule", response_model=TaskResponse)
async def reschedule_task(
    task_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """延期任务"""
    repo = TaskRepository(session)
    task = await repo.get_by_id(task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(status_code=404, detail="任务不存在")
    task.reschedule_count += 1
    if task.reschedule_count >= RESCHEDULE_THRESHOLD:
        task.type = "fallback"
    await repo.update(task)
    return task


@router.delete("/tasks/{task_id}")
async def delete_task(
    task_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """删除任务"""
    repo = TaskRepository(session)
    task = await repo.get_by_id(task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(status_code=404, detail="任务不存在")
    await repo.delete(task)
    return {"message": "删除成功"}


@router.post("/tasks/today/generate", response_model=TodayGenerateResponse)
async def generate_today_tasks(
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """AI 生成今日三件事"""
    goal_repo = GoalRepository(session)
    goals = await goal_repo.get_by_user(user_id)
    goal_titles = [g.title for g in goals]

    api_key = os.getenv("DASHSCOPE_API_KEY", "")
    ai = get_ai_service(api_key=api_key)
    result = await ai.generate_today_tasks(user_profile="希望养成良好习惯、提升自我", goals=goal_titles)
    if not result:
        raise HTTPException(status_code=502, detail="AI 生成今日任务失败，请检查 DASHSCOPE_API_KEY 是否有效")

    log_repo = AIMLLogRepository(session)
    await log_repo.create(
        user_id=user_id,
        action="today_generate",
        input_text=f"goals={goal_titles}",
        output_text=str(result) if result else None,
    )

    task_repo = TaskRepository(session)
    created = {}
    for type_key, pts in [("required", 50), ("optional", 20), ("fallback", 5)]:
        task_data = result.get(type_key)
        if task_data:
            title = task_data.get("title", "")
            task = await task_repo.create(user_id, title, type_key, pts=pts, source="ai")
            created[type_key] = task
        else:
            created[type_key] = None

    return TodayGenerateResponse(
        required=created.get("required"),
        optional=created.get("optional"),
        fallback=created.get("fallback"),
        ai_model=ai.model,
    )
