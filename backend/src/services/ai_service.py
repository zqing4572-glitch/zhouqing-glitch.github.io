"""
AI 服务层 — 百炼（通义千问）封装
"""

import json
from typing import Any

from pycore.core.logger import get_logger
from pycore.integrations.llm import LLMConfig
from pycore.integrations.llm.openai_provider import OpenAIProvider
from pycore.integrations.llm.base import Message

logger = get_logger()

# 百炼 API 地址（OpenAI 兼容格式）
DASHSCOPE_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
DEFAULT_MODEL = "qwen-max"

# 超时配置：连接 10 秒，总超时 120 秒
DEFAULT_TIMEOUT = 120.0


class AIService:
    """百炼 AI 服务封装"""

    def __init__(self, api_key: str, model: str = DEFAULT_MODEL, base_url: str = DASHSCOPE_BASE_URL):
        self.api_key = api_key
        self.model = model
        self.base_url = base_url
        self._provider: OpenAIProvider | None = None

    def _extract_json(self, content: str) -> str:
        """
        从 AI 响应中提取 JSON，处理以下情况：
        1. Markdown ```json 代码块包裹
        2. 直接返回的 JSON（可能有前导空白）
        3. AI 返回的 JSON 字符串值内包含原始换行符（转为 \\n）
        """
        import re

        content = content.strip()
        # 移除 BOM 等 invisible 字符
        content = content.lstrip('\ufeff\u200b\u00a0')

        # 情况1：Markdown 代码块包裹（支持 { 和 [ 开头）
        code_block_match = re.search(r"```(?:json)?\s*(\{[\s\S]*?\}|\[[\s\S]*?\])\s*```", content)
        if code_block_match:
            result = code_block_match.group(1)
        # 情况2：直接以 { 或 [ 开头，找到完整边界
        elif content.startswith("{"):
            first_brace = content.index("{")
            last_brace = content.rindex("}")
            result = content[first_brace : last_brace + 1]
        elif content.startswith("["):
            first_bracket = content.index("[")
            last_bracket = content.rindex("]")
            result = content[first_bracket : last_bracket + 1]
        else:
            result = content

        # 修复：在 JSON 字符串值内部的原始换行符替换为 \n
        # 用状态机逐字符处理，正确追踪是否在字符串内部
        fixed = []
        i = 0
        in_string = False
        while i < len(result):
            c = result[i]
            if c == '"' and (i == 0 or result[i - 1] != '\\'):
                in_string = not in_string
                fixed.append(c)
            elif c == '\n' and in_string:
                # 字符串内部的换行符 -> 转为 \n 转义
                fixed.append('\\n')
            else:
                fixed.append(c)
            i += 1
        return ''.join(fixed)

    @property
    def provider(self) -> OpenAIProvider:
        if self._provider is None:
            config = LLMConfig(
                api_key=self.api_key,
                base_url=self.base_url,
                model=self.model,
                temperature=0.7,
                max_tokens=2048,
                timeout=DEFAULT_TIMEOUT,
            )
            self._provider = OpenAIProvider(config)
        return self._provider

    async def breakdown_goal(self, goal_title: str, goal_type: str) -> dict[str, Any]:
        """
        AI 目标拆解：将一个大目标拆解成季度/月度子目标。

        Args:
            goal_title: 目标名称
            goal_type: 目标类型（annual / quarterly）

        Returns:
            包含 sub_goals 列表的字典
        """
        system_prompt = (
            "你是一个专业的目标管理助手。用户会给你一个目标，你需要将其拆解成可执行的子目标。\n"
            "请以 JSON 格式返回结果，不要有任何额外文字。\n"
            "返回格式：\n"
            '{"sub_goals": [{"title": "子目标名称", "type": "quarterly/monthly", "order": 序号}]}\n'
            "如果是年度目标，拆解成 4 个季度子目标；如果是季度目标，拆解成 3 个月度子目标。"
        )
        user_prompt = f"目标：{goal_title}（类型：{goal_type}）"

        messages = [
            Message(role="system", content=system_prompt),
            Message(role="user", content=user_prompt),
        ]

        try:
            response = await self.provider.chat(messages)
            content = response.content or "{}"

            json_str = self._extract_json(content)

            data = json.loads(json_str)
            return data

        except json.JSONDecodeError as e:
            logger.error(f"AI 响应 JSON 解析失败: {e}, content={content}")
            return {"sub_goals": []}
        except Exception as e:
            logger.error(f"AI 调用失败: {e}")
            return {"sub_goals": []}

    async def generate_content(
        self,
        topic: str,
        style: str = "爆款",
        word_count: int = 500,
    ) -> dict[str, Any]:
        """
        AI 内容创作：根据主题和风格生成文章内容。

        Args:
            topic: 创作主题
            style: 写作风格（爆款 / 专业 / 轻松）
            word_count: 期望字数

        Returns:
            {"title": "标题", "content": "正文内容", "tags": ["#标签1", ...]}
        """
        style_map = {
            "爆款": "吸引眼球的标题、情绪共鸣强、有传播性，适合社交媒体",
            "专业": "逻辑严谨、论据充分、有深度，适合专业平台",
            "轻松": "口语化、幽默风趣、轻松易读，适合日常分享",
        }
        style_desc = style_map.get(style, "爆款")
        system_prompt = (
            f"你是一个顶尖的内容创作者，擅长写作风格：{style_desc}\n"
            "用户给你一个创作主题，你需要生成：\n"
            "1. 一个吸引人的标题\n"
            "2. 正文内容（要求字数见用户输入），结构清晰，有价值\n"
            "3. 3-5个相关标签\n"
            "只返回 JSON 格式，不要有任何额外文字：\n"
            '{"title": "标题", "content": "正文内容（段落之间用 \\n 隔开）", "tags": ["#标签1", "#标签2"]}'
        )
        user_prompt = f"主题：{topic}\n期望字数：约 {word_count} 字\n写作风格：{style}"

        messages = [
            Message(role="system", content=system_prompt),
            Message(role="user", content=user_prompt),
        ]

        try:
            response = await self.provider.chat(messages)
            content = response.content or "{}"

            # 提取 JSON：支持代码块或直接返回
            json_str = self._extract_json(content)

            data = json.loads(json_str)
            return data

        except json.JSONDecodeError as e:
            logger.error(f"AI 内容生成 JSON 解析失败: {e}, content={content}")
            return {"title": "", "content": "", "tags": []}
        except Exception as e:
            logger.error(f"AI 内容生成失败: {e}")
            return {"title": "", "content": "", "tags": []}

    async def generate_today_tasks(
        self,
        user_profile: str = "",
        goals: list[str] | None = None,
    ) -> dict[str, Any]:
        """
        AI 生成今日三件事：根据用户画像和目标，生成必做/可做/保底各 1 个任务。

        Returns:
            {"required": {"title": "...", "pts": 50}, "optional": {...}, "fallback": {...}}
        """
        goals_text = "\n".join(f"- {g}" for g in (goals or []))
        system_prompt = (
            "你是一个专业的个人成长教练。根据用户的目标和当前状态，"
            "生成今日要做的三件事：\n"
            "1. 必做（required）：最重要、最有影响力的 1 件事\n"
            "2. 可做（optional）：重要但有时间灵活性的 1 件事\n"
            "3. 保底（fallback）：最小阻力、保证今日有产出的 1 件事\n"
            "请以 JSON 格式返回，不要有任何额外文字：\n"
            '{"required": {"title": "任务标题", "pts": 积分}, '
            '"optional": {"title": "任务标题", "pts": 积分}, '
            '"fallback": {"title": "任务标题", "pts": 积分}}'
        )
        user_prompt = (
            f"我的目标：\n{goals_text or '（暂无具体目标）'}\n"
            f"我的情况：{user_profile or '希望养成良好习惯、提升自我'}"
        )

        messages = [
            Message(role="system", content=system_prompt),
            Message(role="user", content=user_prompt),
        ]

        try:
            response = await self.provider.chat(messages)
            content = response.content or "{}"

            json_str = self._extract_json(content)
            data = json.loads(json_str)
            return data

        except json.JSONDecodeError as e:
            logger.error(f"AI 今日任务 JSON 解析失败: {e}, content={content}")
            return {}
        except Exception as e:
            logger.error(f"AI 今日任务生成失败: {e}")
            return {}


# 全局单例（延迟初始化）
_ai_service: AIService | None = None
_global_api_key: str = ""
_global_model: str = DEFAULT_MODEL
_global_base_url: str = DASHSCOPE_BASE_URL


def get_ai_service(
    api_key: str = "",
    model: str = DEFAULT_MODEL,
    base_url: str = DASHSCOPE_BASE_URL,
) -> AIService:
    global _ai_service, _global_api_key, _global_model, _global_base_url

    # 如果 key 变了，重建单例
    if api_key and api_key != _global_api_key:
        _ai_service = None

    if _ai_service is None:
        if not api_key:
            logger.warning("AI 服务未配置 DASHSCOPE_API_KEY")
        _global_api_key = api_key or "mock-key"
        _global_model = model
        _global_base_url = base_url
        _ai_service = AIService(api_key=_global_api_key, model=_global_model, base_url=_global_base_url)
    return _ai_service


async def generate_weekly_plan(goals: list[str]) -> list[dict]:
    """AI 生成周计划"""
    goals_text = "\n".join(f"- {g}" for g in goals)
    system_prompt = (
        "你是专业的个人成长教练。根据用户目标生成一周 7 天的每日任务计划。\n"
        "每天 1-2 个关键任务，JSON 数组格式：\n"
        '[{"title": "任务", "date": "周一", "day": "day1"}]\n'
        "只返回 JSON 数组，不要额外文字。"
    )
    user_prompt = f"我的目标：\n{goals_text or '（暂无目标）'}\n请生成本周计划。"
    try:
        provider = get_ai_service().provider
        resp = await provider.chat([Message(role="system", content=system_prompt), Message(role="user", content=user_prompt)])
        content = (resp.content or "[]").strip()

        # 提取 JSON 数组
        import re
        code_match = re.search(r"```(?:json)?\s*(\[[\s\S]*?\])\s*```", content)
        if code_match:
            content = code_match.group(1)
        elif content.startswith("["):
            content = content[content.index("["):content.rindex("]") + 1]

        return json.loads(content)
    except Exception as e:
        logger.error(f"AI 周计划生成失败: {e}")
        return []


async def generate_monthly_plan(goals: list[str]) -> list[dict]:
    """AI 生成月计划"""
    goals_text = "\n".join(f"- {g}" for g in goals)
    system_prompt = (
        "你是专业的个人成长教练。根据用户目标生成一个月里程碑计划。\n"
        "按周划分 4 周关键目标，JSON 数组格式：\n"
        '[{"title": "第1周目标", "date": "Week 1", "day": "week1"}]\n'
        "只返回 JSON 数组，不要额外文字。"
    )
    user_prompt = f"我的目标：\n{goals_text or '（暂无目标）'}\n请生成本月计划。"
    try:
        provider = get_ai_service().provider
        resp = await provider.chat([Message(role="system", content=system_prompt), Message(role="user", content=user_prompt)])
        content = (resp.content or "[]").strip()

        # 提取 JSON 数组
        import re
        code_match = re.search(r"```(?:json)?\s*(\[[\s\S]*?\])\s*```", content)
        if code_match:
            content = code_match.group(1)
        elif content.startswith("["):
            content = content[content.index("["):content.rindex("]") + 1]

        return json.loads(content)
    except Exception as e:
        logger.error(f"AI 月计划生成失败: {e}")
        return []


def reset_ai_service():
    """重置 AI 服务单例（用于测试或配置变更后重建）"""
    global _ai_service
    _ai_service = None
