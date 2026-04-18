"""
提醒相关 Pydantic 模型
"""

from pydantic import BaseModel


class ReminderCreate(BaseModel):
    title: str
    time: str  # HH:MM
    repeat: str = "once"  # once, daily, weekly
    channel: str = "in_app"  # in_app, wecom, feishu, dingtalk


class ReminderUpdate(BaseModel):
    title: str | None = None
    time: str | None = None
    repeat: str | None = None
    channel: str | None = None
    enabled: bool | None = None


class ReminderResponse(BaseModel):
    id: str
    user_id: str
    title: str
    time: str
    repeat: str
    enabled: bool
    channel: str
    wecom_webhook: str | None = None
    feishu_webhook: str | None = None
    dingtalk_webhook: str | None = None

    class Config:
        from_attributes = True
