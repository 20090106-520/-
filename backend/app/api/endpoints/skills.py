"""技能系统 API 端点

提供技能列表查询、技能详情、技能调用等接口。
"""

from fastapi import APIRouter, Depends, Query
from sqlmodel import Session
from typing import Optional, List

from app.db.session import get_session
from app.services.ai.skills.registry import get_skill, get_all_skills, get_skills_by_category
from app.services.ai.skills.base import SkillContext, SkillResult

router = APIRouter()


@router.get("/skills", summary="获取技能列表")
def list_skills(
    category: Optional[str] = Query(None, description="按分类筛选: writing/analysis/management/creative"),
):
    """获取所有可用的 Agent 技能列表"""
    if category:
        skills = get_skills_by_category(category)
    else:
        skills = get_all_skills()

    return {
        "success": True,
        "skills": [s.to_dict() for s in skills],
        "count": len(skills),
    }


@router.get("/skills/{skill_name}", summary="获取技能详情")
def get_skill_detail(skill_name: str):
    """获取指定技能的详细信息"""
    s = get_skill(skill_name)
    if not s:
        return {"success": False, "error": f"技能 '{skill_name}' 不存在"}

    return {
        "success": True,
        "skill": s.to_dict(),
    }


@router.get("/skills/categories", summary="获取技能分类列表")
def list_skill_categories():
    """获取所有技能分类"""
    skills = get_all_skills()
    categories = sorted(set(s.category for s in skills))
    category_info = []
    for cat in categories:
        cat_skills = get_skills_by_category(cat)
        category_info.append({
            "name": cat,
            "count": len(cat_skills),
            "skills": [s.to_dict() for s in cat_skills],
        })

    return {
        "success": True,
        "categories": category_info,
        "total_count": len(skills),
    }


@router.post("/skills/{skill_name}/invoke", summary="调用技能")
async def invoke_skill(
    skill_name: str,
    project_id: int = Query(..., description="项目ID"),
    user_prompt: str = Query("", description="用户指令"),
    card_id: Optional[int] = Query(None, description="关联卡片ID"),
    session: Session = Depends(get_session),
):
    """调用指定技能"""
    s = get_skill(skill_name)
    if not s:
        return {"success": False, "error": f"技能 '{skill_name}' 不存在"}

    ctx = SkillContext(
        session=session,
        project_id=project_id,
        card_id=card_id,
        user_prompt=user_prompt,
    )

    try:
        result: SkillResult = await s.execute(ctx)
        return result.model_dump()
    except Exception as e:
        return {"success": False, "error": str(e)}