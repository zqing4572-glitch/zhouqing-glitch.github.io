"""
知识库路由
"""

from fastapi import APIRouter, HTTPException, Depends, Body
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.knowledge import KnowledgeItemResponse, KnowledgeCreateRequest
from src.repositories.knowledge_repo import KnowledgeRepository
from src.db.session import get_session
from src.api.deps import get_user_id

router = APIRouter()


@router.get("/knowledge", response_model=list[KnowledgeItemResponse])
async def list_knowledge(
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """获取用户知识库列表"""
    repo = KnowledgeRepository(session)
    items = await repo.get_by_user(user_id)
    return items


@router.post("/knowledge", response_model=KnowledgeItemResponse)
async def create_knowledge(
    req: KnowledgeCreateRequest,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """创建知识条目"""
    repo = KnowledgeRepository(session)
    item = await repo.create(
        user_id=user_id,
        title=req.title,
        source=req.source or "manual",
        content=req.content,
        summary=req.summary,
        source_url=req.source_url,
        tags=req.tags,
    )
    return item


@router.patch("/knowledge/{item_id}", response_model=KnowledgeItemResponse)
async def update_knowledge(
    item_id: str,
    req: KnowledgeCreateRequest,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """更新知识条目"""
    repo = KnowledgeRepository(session)
    item = await repo.get_by_id(item_id)
    if not item or item.user_id != user_id:
        raise HTTPException(status_code=404, detail="知识条目不存在")
    item.title = req.title
    if req.content is not None:
        item.content = req.content
    if req.summary is not None:
        item.summary = req.summary
    if req.tags is not None:
        item.tags = req.tags
    if req.source_url is not None:
        item.source_url = req.source_url
    await repo.update(item)
    return item


@router.delete("/knowledge/{item_id}")
async def delete_knowledge(
    item_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """删除知识条目"""
    repo = KnowledgeRepository(session)
    item = await repo.get_by_id(item_id)
    if not item or item.user_id != user_id:
        raise HTTPException(status_code=404, detail="知识条目不存在")
    await repo.delete(item)
    return {"message": "删除成功"}
