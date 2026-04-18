"""
提醒路由
"""

import httpx
import logging
from pydantic import BaseModel
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.reminder import ReminderCreate, ReminderUpdate, ReminderResponse
from src.db.session import get_session
from src.api.deps import get_user_id

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/reminders", response_model=list[ReminderResponse])
async def list_reminders(
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    from sqlalchemy import select
    from src.db.models import Reminder
    result = await session.execute(select(Reminder).where(Reminder.user_id == user_id))
    return list(result.scalars().all())


@router.post("/reminders", response_model=ReminderResponse)
async def create_reminder(
    req: ReminderCreate,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    from src.db.models import Reminder
    reminder = Reminder(
        user_id=user_id,
        title=req.title,
        time=req.time,
        repeat=req.repeat,
        channel=req.channel,
        enabled=True,
    )
    session.add(reminder)
    await session.commit()
    await session.refresh(reminder)
    return reminder


@router.delete("/reminders/{reminder_id}")
async def delete_reminder(
    reminder_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    from sqlalchemy import select
    from src.db.models import Reminder
    result = await session.execute(select(Reminder).where(Reminder.id == reminder_id))
    reminder = result.scalar_one_or_none()
    if not reminder or reminder.user_id != user_id:
        raise HTTPException(status_code=404, detail="提醒不存在")
    await session.delete(reminder)
    await session.commit()
    return {"message": "删除成功"}


@router.patch("/reminders/{reminder_id}")
async def update_reminder(
    reminder_id: str,
    req: ReminderUpdate,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    from sqlalchemy import select
    from src.db.models import Reminder
    result = await session.execute(select(Reminder).where(Reminder.id == reminder_id))
    reminder = result.scalar_one_or_none()
    if not reminder or reminder.user_id != user_id:
        raise HTTPException(status_code=404, detail="提醒不存在")
    if req.title is not None:
        reminder.title = req.title
    if req.time is not None:
        reminder.time = req.time
    if req.repeat is not None:
        reminder.repeat = req.repeat
    if req.channel is not None:
        reminder.channel = req.channel
    if req.enabled is not None:
        reminder.enabled = req.enabled
    await session.commit()
    await session.refresh(reminder)
    return reminder


@router.post("/reminders/{reminder_id}/send-test")
async def test_reminder(
    reminder_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    from sqlalchemy import select
    from src.db.models import Reminder
    result = await session.execute(select(Reminder).where(Reminder.id == reminder_id))
    reminder = result.scalar_one_or_none()
    if not reminder or reminder.user_id != user_id:
        raise HTTPException(status_code=404, detail="提醒不存在")

    msg = f"【测试提醒】{reminder.title} - {reminder.time}"

    # 企业微信
    if reminder.channel == "wecom" and reminder.wecom_webhook:
        try:
            async with httpx.AsyncClient() as client:
                await client.post(
                    reminder.wecom_webhook,
                    json={"msgtype": "text", "text": {"content": msg}},
                    timeout=5.0,
                )
            return {"message": "企微通知发送成功"}
        except Exception as e:
            return {"message": f"企微发送失败: {e}"}

    # 飞书
    if reminder.channel == "feishu" and reminder.feishu_webhook:
        try:
            async with httpx.AsyncClient() as client:
                await client.post(
                    reminder.feishu_webhook,
                    json={
                        "msg_type": "text",
                        "content": {"text": msg},
                    },
                    timeout=5.0,
                )
            return {"message": "飞书通知发送成功"}
        except Exception as e:
            return {"message": f"飞书发送失败: {e}"}

    # 钉钉
    if reminder.channel == "dingtalk" and reminder.dingtalk_webhook:
        try:
            async with httpx.AsyncClient() as client:
                await client.post(
                    reminder.dingtalk_webhook,
                    json={
                        "msgtype": "text",
                        "text": {"content": msg},
                    },
                    timeout=5.0,
                )
            return {"message": "钉钉通知发送成功"}
        except Exception as e:
            return {"message": f"钉钉发送失败: {e}"}

    return {"message": "测试通知（站内）"}


# ─── Webhook 绑定接口 ─────────────────────────────────────────
class WebhookBindRequest(BaseModel):
    channel: str  # wecom | feishu | dingtalk
    webhook_url: str


@router.post("/reminders/{reminder_id}/bind-webhook")
async def bind_webhook(
    reminder_id: str,
    req: WebhookBindRequest,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """
    绑定飞书/钉钉/企微 Webhook URL。
    """
    from sqlalchemy import select
    from src.db.models import Reminder
    result = await session.execute(select(Reminder).where(Reminder.id == reminder_id))
    reminder = result.scalar_one_or_none()
    if not reminder or reminder.user_id != user_id:
        raise HTTPException(status_code=404, detail="提醒不存在")

    if req.channel == "wecom":
        reminder.wecom_webhook = req.webhook_url
        reminder.channel = "wecom"
    elif req.channel == "feishu":
        reminder.feishu_webhook = req.webhook_url
        reminder.channel = "feishu"
    elif req.channel == "dingtalk":
        reminder.dingtalk_webhook = req.webhook_url
        reminder.channel = "dingtalk"
    else:
        raise HTTPException(status_code=400, detail="不支持的渠道")

    await session.commit()
    return {"message": "Webhook 绑定成功", "channel": req.channel}


@router.post("/reminders/{reminder_id}/test-webhook")
async def test_webhook(
    reminder_id: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """
    测试发送提醒（触发真实推送）。
    """
    from sqlalchemy import select
    from src.db.models import Reminder
    result = await session.execute(select(Reminder).where(Reminder.id == reminder_id))
    reminder = result.scalar_one_or_none()
    if not reminder or reminder.user_id != user_id:
        raise HTTPException(status_code=404, detail="提醒不存在")

    msg = f"【提醒测试】{reminder.title} - {reminder.time}"
    success = False
    channel_name = "站内"

    if reminder.channel == "wecom" and reminder.wecom_webhook:
        try:
            async with httpx.AsyncClient() as client:
                r = await client.post(
                    reminder.wecom_webhook,
                    json={"msgtype": "text", "text": {"content": msg}},
                    timeout=5.0,
                )
                success = r.status_code == 200
            channel_name = "企业微信"
        except Exception:
            pass

    elif reminder.channel == "feishu" and reminder.feishu_webhook:
        try:
            async with httpx.AsyncClient() as client:
                r = await client.post(
                    reminder.feishu_webhook,
                    json={"msg_type": "text", "content": {"text": msg}},
                    timeout=5.0,
                )
                success = r.status_code == 200
            channel_name = "飞书"
        except Exception:
            pass

    elif reminder.channel == "dingtalk" and reminder.dingtalk_webhook:
        try:
            async with httpx.AsyncClient() as client:
                r = await client.post(
                    reminder.dingtalk_webhook,
                    json={"msgtype": "text", "text": {"content": msg}},
                    timeout=5.0,
                )
                success = r.status_code == 200
            channel_name = "钉钉"
        except Exception:
            pass

    if success:
        return {"success": True, "message": f"{channel_name} 通知发送成功"}
    else:
        return {"success": False, "message": f"{channel_name} 通知发送失败，请检查 Webhook URL"}
