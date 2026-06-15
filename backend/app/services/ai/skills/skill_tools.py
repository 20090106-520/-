"""Agent 技能工具函数

灵感助手/工作流 Agent 可通过这些工具发现、查询和调用技能。
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from langchain_core.tools import tool
from loguru import logger

from .registry import get_skill, get_all_skills, get_skills_by_category
from .base import SkillContext


@tool
def list_skills(category: Optional[str] = None) -> Dict[str, Any]:
    """列出所有可用的写作技能

    Args:
        category: 技能分类（可选），可选值：writing/analysis/management/creative

    Returns:
        skills: 技能列表
        count: 技能数量
    """
    if category:
        skills = get_skills_by_category(category)
    else:
        skills = get_all_skills()

    result = {
        "success": True,
        "skills": [s.to_dict() for s in skills],
        "count": len(skills),
    }
    logger.info(f"[Skills.list_skills] 返回 {len(skills)} 个技能")
    return result


@tool
def get_skill_info(skill_name: str) -> Dict[str, Any]:
    """获取指定技能的详细信息

    Args:
        skill_name: 技能名称标识

    Returns:
        技能详细信息
    """
    s = get_skill(skill_name)
    if not s:
        return {"success": False, "error": f"技能 '{skill_name}' 不存在"}

    return {
        "success": True,
        "skill": s.to_dict(),
    }


@tool
def invoke_skill(
    skill_name: str,
    user_prompt: str = "",
    card_id: Optional[int] = None,
    variables: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """调用指定技能执行创作任务

    Args:
        skill_name: 技能名称标识
        user_prompt: 用户的创作要求
        card_id: 关联的卡片ID（可选）
        variables: 额外变量（可选）

    Returns:
        技能执行结果
    """
    from app.services.ai.assistant.tools import _get_deps

    deps = _get_deps()
    s = get_skill(skill_name)
    if not s:
        return {"success": False, "error": f"技能 '{skill_name}' 不存在"}

    ctx = SkillContext(
        session=deps.session,
        project_id=deps.project_id,
        card_id=card_id,
        user_prompt=user_prompt,
        variables=variables or {},
    )

    try:
        import asyncio
        loop = None
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            pass

        if loop and loop.is_running():
            import concurrent.futures
            with concurrent.futures.ThreadPoolExecutor() as pool:
                future = pool.submit(asyncio.run, s.execute(ctx))
                result = future.result(timeout=30)
        else:
            result = asyncio.run(s.execute(ctx))

        logger.info(f"[Skills.invoke_skill] 技能 {skill_name} 执行完成: success={result.success}")
        return result.model_dump()
    except Exception as e:
        logger.error(f"[Skills.invoke_skill] 技能 {skill_name} 执行失败: {e}")
        return {"success": False, "error": str(e)}


SKILL_TOOLS = [list_skills, get_skill_info, invoke_skill]

SKILL_TOOL_REGISTRY = {t.name: t for t in SKILL_TOOLS}

SKILL_TOOL_DESCRIPTIONS = "\n".join(
    f"- {t.name}: {t.description}" for t in SKILL_TOOLS
)