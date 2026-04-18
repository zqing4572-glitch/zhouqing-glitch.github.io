"""
复盘路由
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.review import ReviewGenerateResponse
from src.repositories.aiml_log_repo import AIMLLogRepository
from src.db.session import get_session
from src.api.deps import get_user_id

router = APIRouter()

WEEKLY_MOCK = {
    "completion_rate": 0.75,
    "highlights": ["完成了核心项目交付", "连续 5 天早起打卡"],
    "improvements": ["任务延期率偏高", "碎片时间未充分利用"],
    "suggestions": ["优先处理必做任务", "设置每日复盘提醒"],
}


async def get_ai_review(
    user_id: str,
    plan_type: str,
    goals: list[str],
    session: AsyncSession,
) -> ReviewGenerateResponse:
    """调用 AI 生成复盘，或降级为 Mock 数据"""
    from src.services.ai_service import get_ai_service
    ai = get_ai_service()
    log_repo = AIMLLogRepository(session)

    prompt = (
        "你是一个专业的个人成长教练。根据用户的目标和一周/一月的数据，"
        "生成结构化复盘报告。JSON 格式：\n"
        "{\n"
        '  "completion_rate": 0.0-1.0,\n'
        '  "highlights": ["亮点1", "亮点2"],\n'
        '  "improvements": ["改进点1", "改进点2"],\n'
        '  "suggestions": ["建议1", "建议2"],\n'
        '  "summary": "整体总结"\n'
        "}\n"
        "只返回 JSON。"
    )
    user_prompt = f"我的目标：{'/'.join(goals)}\n请生成本{plan_type}复盘报告。"

    try:
        from pycore.integrations.llm.base import Message
        resp = await ai.provider.chat([Message(role="system", content=prompt), Message(role="user", content=user_prompt)])
        content = (resp.content or "{}").strip()
        if "```" in content:
            for line in content.split("\n"):
                if line.strip().startswith("{"):
                    content = line.strip()
                    break
        import json
        data = json.loads(content)
        await log_repo.create(user_id=user_id, action=f"review_{plan_type}", input_text=str(goals), output_text=content)
        return ReviewGenerateResponse(
            type=plan_type,
            period=plan_type,
            completion_rate=data.get("completion_rate", 0.5),
            highlights=data.get("highlights", []),
            improvements=data.get("improvements", []),
            suggestions=data.get("suggestions", []),
            summary=data.get("summary", ""),
            ai_model=ai.model,
        )
    except Exception:
        return ReviewGenerateResponse(
            type=plan_type,
            period=plan_type,
            **WEEKLY_MOCK,
            summary="（Mock 数据）本周完成率 75%，表现良好",
            ai_model="mock",
        )


@router.post("/reviews/generate")
async def generate_review(
    plan_type: str,
    user_id: str = Depends(get_user_id),
    session: AsyncSession = Depends(get_session),
):
    """AI 生成周/月/季度复盘"""
    from src.repositories.goal_repo import GoalRepository
    goal_repo = GoalRepository(session)
    goals = await goal_repo.get_by_user(user_id)
    goal_titles = [g.title for g in goals]

    result = await get_ai_review(user_id, plan_type, goal_titles, session)
    return result
