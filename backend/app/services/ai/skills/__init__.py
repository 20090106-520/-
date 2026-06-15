"""Agent 技能系统

可插拔的技能模块，灵感助手和工作流 Agent 均可调用。
每个技能是一组预定义的工具 + 系统提示词片段 + 上下文模板，
按需注入到 Agent 会话中。
"""

from .registry import (
    SkillRegistry,
    skill,
    get_skill,
    get_all_skills,
    get_skills_by_category,
    discover_skills,
)
from .base import SkillBase, SkillContext, SkillResult
from .skill_tools import SKILL_TOOLS, SKILL_TOOL_REGISTRY, SKILL_TOOL_DESCRIPTIONS

# 导入内置技能以触发 @skill 装饰器注册
from .builtin import *  # noqa: F401,F403

__all__ = [
    "SkillRegistry",
    "skill",
    "get_skill",
    "get_all_skills",
    "get_skills_by_category",
    "discover_skills",
    "SkillBase",
    "SkillContext",
    "SkillResult",
    "SKILL_TOOLS",
    "SKILL_TOOL_REGISTRY",
    "SKILL_TOOL_DESCRIPTIONS",
]
