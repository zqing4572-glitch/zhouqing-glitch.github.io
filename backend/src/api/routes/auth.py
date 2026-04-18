"""
认证路由
"""

import jwt
from datetime import datetime, timedelta
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.auth import SendCodeRequest, VerifyCodeRequest, TokenResponse
from src.repositories.user_repo import UserRepository
from src.db.session import get_session

router = APIRouter()

# JWT 配置
JWT_SECRET = "your-super-secret-jwt-key-change-in-production"
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_DAYS = 7

# 内存验证码缓存（key: phone, value: (code, expires_at)）
_code_cache: dict[str, tuple[str, datetime]] = {}
_CODE_TTL_MINUTES = 10


def _set_code(phone: str, code: str):
    _code_cache[phone] = (code, datetime.utcnow() + timedelta(minutes=_CODE_TTL_MINUTES))


def _get_code(phone: str) -> str | None:
    entry = _code_cache.get(phone)
    if entry is None:
        return None
    code, expires_at = entry
    if datetime.utcnow() > expires_at:
        del _code_cache[phone]
        return None
    return code


def create_token(user_id: str) -> str:
    expire = datetime.utcnow() + timedelta(days=JWT_EXPIRE_DAYS)
    payload = {"sub": user_id, "exp": expire}
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


@router.post("/auth/send-code", response_model=dict)
async def send_code(req: SendCodeRequest, session: AsyncSession = Depends(get_session)):
    """发送验证码（Mock: 固定 123456，10分钟有效期）"""
    code = "123456"
    _set_code(req.phone, code)

    repo = UserRepository(session)
    user = await repo.get_by_phone(req.phone)
    if not user:
        user = await repo.create(req.phone)
    return {"message": "验证码已发送", "code": code}


@router.post("/auth/verify", response_model=TokenResponse)
async def verify_code(req: VerifyCodeRequest, session: AsyncSession = Depends(get_session)):
    """验证验证码并登录"""
    repo = UserRepository(session)
    user = await repo.get_by_phone(req.phone)
    if not user:
        raise HTTPException(status_code=400, detail="请先获取验证码")

    saved_code = _get_code(req.phone)
    if saved_code is None:
        raise HTTPException(status_code=400, detail="验证码已过期，请重新获取")
    if saved_code != req.code:
        raise HTTPException(status_code=400, detail="验证码错误")

    token = create_token(user.id)
    return TokenResponse(
        access_token=token,
        user_id=user.id,
        nickname=user.nickname,
        profile_complete=user.profile_complete,
    )
