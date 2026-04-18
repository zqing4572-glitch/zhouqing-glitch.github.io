"""
节律执行助手 - 后端入口
"""

from dotenv import load_dotenv
import os
load_dotenv(os.path.join(os.path.dirname(__file__), "..", "..", ".env"))

from pycore.core import Logger, LoggerConfig, LogLevel, get_logger
from pycore.api import APIServer, APIConfig

from src.db import models  # noqa: F401
from src.db.session import engine, init_db, close_db
from src.api.routes.auth import router as auth_router
from src.api.routes.users import router as users_router
from src.api.routes.goals import router as goals_router
from src.api.routes.tasks import router as tasks_router
from src.api.routes.plans import router as plans_router
from src.api.routes.reminders import router as reminders_router
from src.api.routes.rewards import router as rewards_router
from src.api.routes.reviews import router as reviews_router
from src.api.routes.settings import router as settings_router
from src.api.routes.knowledge import router as knowledge_router
from src.api.routes.creation import router as creation_router
from src.api.routes.health import router as health_router

Logger.configure(LoggerConfig(level=LogLevel.INFO, app_name="rhythm-assistant", json_format=False))
logger = get_logger()


def _validate_env():
    """服务端启动时校验关键环境变量，不合规时打印警告（不阻断启动）"""
    api_key = os.getenv("DASHSCOPE_API_KEY", "")
    base_url = os.getenv("DASHSCOPE_BASE_URL", "") or os.getenv("AI_BASE_URL", "")
    model = os.getenv("DASHSCOPE_MODEL", "") or os.getenv("AI_MODEL", "")

    if not api_key or api_key in ("your-dashscope-api-key", ""):
        logger.warning("⚠️  DASHSCOPE_API_KEY 未配置或为占位符，AI 功能将使用 Mock 模式")
    else:
        masked = f"{api_key[:6]}... (共{len(api_key)}位)"
        logger.info(f"✅ DASHSCOPE_API_KEY 已配置: {masked}")

    resolved_base = base_url or "https://dashscope.aliyuncs.com/compatible-mode/v1 (使用默认)"
    resolved_model = model or "qwen-max (使用默认)"
    logger.info(f"📡 BASE_URL: {resolved_base}")
    logger.info(f"🤖 MODEL: {resolved_model}")


_validate_env()

server = APIServer(APIConfig(
    title="节律执行助手",
    version="0.1.0",
    host="0.0.0.0",
    port=8000,
    debug=True,
    cors_origins=["http://localhost:3000"],
))

server.on_startup(init_db)
server.on_shutdown(close_db)

server.include_router(auth_router, prefix="/api/v1")
server.include_router(users_router, prefix="/api/v1")
server.include_router(goals_router, prefix="/api/v1")
server.include_router(tasks_router, prefix="/api/v1")
server.include_router(plans_router, prefix="/api/v1")
server.include_router(reminders_router, prefix="/api/v1")
server.include_router(rewards_router, prefix="/api/v1")
server.include_router(reviews_router, prefix="/api/v1")
server.include_router(settings_router, prefix="/api/v1")
server.include_router(knowledge_router, prefix="/api/v1")
server.include_router(creation_router, prefix="/api/v1")
server.include_router(health_router, prefix="/api")

app = server.app
