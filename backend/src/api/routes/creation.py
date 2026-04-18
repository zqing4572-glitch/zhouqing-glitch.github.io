"""
创作路由
"""

import logging
import os
import time
import uuid
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import JSONResponse

from src.services.ai_service import get_ai_service
from src.api.deps import get_user_id
from pydantic import BaseModel, field_validator

logger = logging.getLogger(__name__)

# ─── 环境变量配置 ──────────────────────────────────────
API_KEY = os.getenv("DASHSCOPE_API_KEY", "")
BASE_URL = os.getenv("DASHSCOPE_BASE_URL", "") or os.getenv("AI_BASE_URL", "") or "https://dashscope.aliyuncs.com/compatible-mode/v1"
MODEL = os.getenv("DASHSCOPE_MODEL", "") or os.getenv("AI_MODEL", "qwen-max")

router = APIRouter()


def _is_valid_key(key: str) -> bool:
    return bool(key and key not in ("your-dashscope-api-key", "") and len(key) > 10)


def mask_key(key: str) -> str:
    if not key or len(key) <= 6:
        return "****"
    return f"{key[:6]}...({len(key)}位)"


# ─── 统一错误响应 ─────────────────────────────────────
class ErrorCode:
    BACKEND_UNAVAILABLE = "BACKEND_UNAVAILABLE"
    ROUTE_NOT_FOUND = "ROUTE_NOT_FOUND"
    INVALID_PAYLOAD = "INVALID_PAYLOAD"
    ENV_MISSING = "ENV_MISSING"
    MODEL_PROVIDER_ERROR = "MODEL_PROVIDER_ERROR"
    NETWORK_TIMEOUT = "NETWORK_TIMEOUT"
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"


class ErrorResponse(BaseModel):
    success: bool = False
    errorCode: str
    errorMessage: str
    debug: dict | None = None


def error_json(code: str, message: str, debug: dict | None = None, status: int = 500) -> JSONResponse:
    return JSONResponse(
        status_code=status,
        content=ErrorResponse(
            success=False,
            errorCode=code,
            errorMessage=message,
            debug=debug,
        ).model_dump(exclude_none=True),
    )


# ─── 诊断接口 ──────────────────────────────────────────
class DebugDashScopeResponse(BaseModel):
    backend_running: bool
    api_key_configured: bool
    api_key_masked: str
    base_url: str
    model: str
    mode: str  # "real" | "mock"


class DebugGenerateResponse(BaseModel):
    route_hit: bool
    environment: str
    api_key_valid: bool
    api_key_masked: str
    base_url: str
    model: str
    mode: str  # "real" | "mock"
    last_error_summary: str | None


# 全局记录最近一次生成错误（由 generate_content route 写入）
_last_generate_error: dict | None = None


@router.get("/debug/generate", response_model=DebugGenerateResponse)
async def debug_generate():
    """
    生成接口诊断（仅开发环境）。

    返回：是否命中路由、运行环境、关键环境变量状态、生成模式、最近错误摘要。
    敏感信息仅返回 masked 版本。
    """
    is_dev = os.getenv("NODE_ENV", "development") in ("development", "dev", "debug")
    is_valid = _is_valid_key(API_KEY)
    env = "development" if is_dev else "production"

    summary = None
    if _last_generate_error:
        code = _last_generate_error.get("errorCode", "")
        msg = _last_generate_error.get("errorMessage", "")[:60]
        summary = f"[{code}] {msg}"

    return DebugGenerateResponse(
        route_hit=True,
        environment=env,
        api_key_valid=is_valid,
        api_key_masked=mask_key(API_KEY) if API_KEY else "未配置",
        base_url=BASE_URL,
        model=MODEL,
        mode="real" if is_valid else "mock",
        last_error_summary=summary,
    )


@router.get("/debug/dashscope", response_model=DebugDashScopeResponse)
async def debug_dashscope():
    is_valid = _is_valid_key(API_KEY)
    return DebugDashScopeResponse(
        backend_running=True,
        api_key_configured=is_valid,
        api_key_masked=mask_key(API_KEY) if API_KEY else "未配置",
        base_url=BASE_URL,
        model=MODEL,
        mode="real" if is_valid else "mock",
    )


# ─── 创作内容生成 ──────────────────────────────────────
class ContentGenerateRequest(BaseModel):
    topic: str
    style: str = "爆款"
    word_count: int = 500

    @field_validator("topic")
    @classmethod
    def topic_not_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("topic 不能为空")
        return v.strip()

    @field_validator("word_count")
    @classmethod
    def word_count_range(cls, v: int) -> int:
        if v < 100 or v > 5000:
            raise ValueError("word_count 必须在 100-5000 之间")
        return v


class ContentGenerateResponse(BaseModel):
    success: bool = True
    title: str
    content: str
    tags: list[str]
    mock: bool = False
    trace_id: str


MOCK_CONTENT = {
    "title": "用 AI 赋能个人成长：效率提升 10 倍的实战方法",
    "content": (
        "在这个快节奏的时代，我们每天都要处理大量的信息和任务。\n\n"
        "你是否曾经感到时间不够用？是否在繁忙的工作中迷失了方向？\n\n"
        "今天，我想和你分享如何利用 AI 工具，让你的个人成长效率提升 10 倍。\n\n"
        "首先，明确你的核心目标。AI 可以帮助我们分析数据、生成内容，但最终的方向盘仍然握在我们手中。\n\n"
        "其次，建立系统化的执行流程。每天设定 3 个关键任务，用 AI 来处理琐碎的搜索和整理工作。\n\n"
        "最后，保持复盘的习惯。AI 生成的内容需要我们筛选和优化，在迭代中不断提升。\n\n"
        "记住：AI 是放大器，而不是替代者。用好 AI，让它成为你成长路上的得力助手！"
    ),
    "tags": ["#AI效率", "#个人成长", "#时间管理", "#智能助手"],
}


@router.post("/content/generate")
async def generate_content(
    req: Request,
    body: ContentGenerateRequest,
    user_id: str = Depends(get_user_id),
):
    """
    AI 内容创作。
    优先调用百炼，API key 无效或调用失败时自动降级为 mock。
    统一返回带 errorCode 的结构。
    """
    global _last_generate_error
    trace_id = str(uuid.uuid4())[:8]
    start_time = time.time()

    logger.info(f"[{trace_id}] 📝 开始生成内容: topic={body.topic!r}, style={body.style}, word_count={body.word_count}, user={user_id}")

    api_key = API_KEY
    is_mock = not _is_valid_key(api_key)

    # Mock 模式（预检失败）
    if is_mock:
        logger.warning(f"[{trace_id}] ⚠️ DASHSCOPE_API_KEY 未配置或无效，使用 Mock 模式")
        elapsed = time.time() - start_time
        logger.info(f"[{trace_id}] ✅ 生成完成 (mock): {elapsed:.2f}s")
        _last_generate_error = None  # 清除历史错误
        return ContentGenerateResponse(
            success=True,
            title=MOCK_CONTENT["title"],
            content=MOCK_CONTENT["content"],
            tags=MOCK_CONTENT["tags"],
            mock=True,
            trace_id=trace_id,
        )

    # 真实调用
    try:
        ai = get_ai_service(api_key=api_key, model=MODEL, base_url=BASE_URL)
        logger.debug(f"[{trace_id}] 🤖 调用 AI service...")

        result = await ai.generate_content(
            topic=body.topic,
            style=body.style,
            word_count=body.word_count,
        )

        if result.get("content"):
            elapsed = time.time() - start_time
            logger.info(f"[{trace_id}] ✅ 生成完成 (real): {elapsed:.2f}s, content_len={len(result.get('content',''))}")
            _last_generate_error = None  # 清除历史错误
            return ContentGenerateResponse(
                success=True,
                title=result.get("title", ""),
                content=result.get("content", ""),
                tags=result.get("tags", []),
                mock=False,
                trace_id=trace_id,
            )

        # AI 返回空内容
        err = f"[{trace_id}] ❌ AI 返回内容为空 (DASHSCOPE_API_KEY 可能无效)"
        logger.error(err)
        _last_generate_error = {"errorCode": ErrorCode.MODEL_PROVIDER_ERROR, "errorMessage": "AI 服务返回内容为空，可能是 API Key 无效或已过期"}
        return error_json(
            ErrorCode.MODEL_PROVIDER_ERROR,
            "AI 服务返回内容为空，可能是 API Key 无效或已过期",
            {"trace_id": trace_id, "api_key_masked": mask_key(api_key)},
            status=502,
        )

    except HTTPException:
        _last_generate_error = {"errorCode": ErrorCode.INTERNAL_SERVER_ERROR, "errorMessage": "HTTP 内部错误"}
        raise
    except Exception as e:
        err_str = str(e)
        err_type = type(e).__name__
        elapsed = time.time() - start_time

        # 分类错误
        if "401" in err_str or "invalid_api_key" in err_str or "Incorrect API key" in err_str:
            logger.warning(f"[{trace_id}] ⚠️ AI 认证失败 (401)，自动降级: {err_str[:80]}")
            logger.info(f"[{trace_id}] ✅ 生成完成 (mock fallback): {elapsed:.2f}s")
            _last_generate_error = None  # 已自动降级，不算错误
            return ContentGenerateResponse(
                success=True,
                title=MOCK_CONTENT["title"],
                content=MOCK_CONTENT["content"],
                tags=MOCK_CONTENT["tags"],
                mock=True,
                trace_id=trace_id,
            )

        if "timeout" in err_str.lower() or "TimedOut" in err_type:
            logger.error(f"[{trace_id}] ❌ 网络超时: {err_str[:100]}")
            _last_generate_error = {"errorCode": ErrorCode.NETWORK_TIMEOUT, "errorMessage": "AI 请求超时"}
            return error_json(
                ErrorCode.NETWORK_TIMEOUT,
                "AI 请求超时，请稍后重试",
                {"trace_id": trace_id, "elapsed_s": round(elapsed, 2)},
                status=504,
            )

        if "connection" in err_str.lower() or "ConnectionError" in err_type:
            logger.error(f"[{trace_id}] ❌ 连接错误: {err_str[:100]}")
            _last_generate_error = {"errorCode": ErrorCode.MODEL_PROVIDER_ERROR, "errorMessage": "无法连接到百炼 API"}
            return error_json(
                ErrorCode.MODEL_PROVIDER_ERROR,
                "无法连接到百炼 API，请检查网络或 BASE_URL 配置",
                {"trace_id": trace_id, "base_url": BASE_URL},
                status=502,
            )

        # 其他未知异常 → 尝试降级 mock 并记录
        logger.error(f"[{trace_id}] ❌ AI 生成异常 [{err_type}]: {err_str[:200]}")
        logger.info(f"[{trace_id}] ✅ 生成完成 (exception mock fallback): {elapsed:.2f}s")
        _last_generate_error = {"errorCode": ErrorCode.MODEL_PROVIDER_ERROR, "errorMessage": f"{err_type}: {err_str[:80]}"}
        return ContentGenerateResponse(
            success=True,
            title=MOCK_CONTENT["title"],
            content=MOCK_CONTENT["content"],
            tags=MOCK_CONTENT["tags"],
            mock=True,
            trace_id=trace_id,
        )
