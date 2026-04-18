"""
设置路由 — 企微 Webhook 绑定
"""

from fastapi import APIRouter, HTTPException, Depends, Body
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.session import get_session
from src.api.deps import get_user_id

router = APIRouter()


@router.post("/settings/wecom-webhook")
async def bind_wecom_webhook(
    webhook_url: str = Body(..., embed=True),
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """绑定企业微信群机器人 Webhook URL"""
    if not webhook_url.startswith("https://qyapi.weixin.qq.com/"):
        raise HTTPException(status_code=400, detail="Webhook URL 无效")

    from sqlalchemy import select, update
    from src.db.models import User
    await session.execute(
        update(User).where(User.id == user_id).values(avatar=webhook_url)
    )
    await session.commit()
    return {"message": "企微 Webhook 绑定成功"}


@router.delete("/settings/wecom-webhook")
async def unbind_wecom_webhook(
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """解除企微 Webhook 绑定"""
    from sqlalchemy import select, update
    from src.db.models import User
    await session.execute(
        update(User).where(User.id == user_id).values(avatar=None)
    )
    await session.commit()
    return {"message": "企微 Webhook 已解除"}
