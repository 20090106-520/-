"""伏笔管理技能"""

from __future__ import annotations

from ..base import SkillBase, SkillContext, SkillResult
from ..registry import skill


@skill
class ForeshadowManagementSkill(SkillBase):
    """伏笔管理技能

    帮助用户埋设、追踪和回收伏笔，确保长篇创作中的伏笔不遗漏。
    """

    name = "foreshadow_management"
    label = "伏笔管理"
    description = "伏笔的埋设、追踪与回收，确保长篇中伏笔不遗漏"
    category = "management"
    system_prompt_fragment = (
        "【伏笔管理技能】你是一位伏笔管理专家。当用户需要埋设或回收伏笔时，请从以下维度引导：\n"
        "1. 伏笔类型：目标型（角色目标）、物品型（关键道具）、人物型（隐藏身份）、事件型（前史悬念）\n"
        "2. 埋设原则：自然融入当前情节，不突兀\n"
        "3. 提醒间隔：每隔若干章节自然提及，保持读者记忆\n"
        "4. 回收时机：在最佳戏剧时刻揭示，制造惊喜或震撼\n"
        "5. 状态追踪：open（已埋未收）→ reminded（已提醒）→ resolved（已回收）\n"
        "请帮助用户检查未回收的伏笔，并建议回收时机。"
    )
    context_template = (
        "当前章节:@type:章节正文[previous:1].{content.title,content.chapter_number}\n"
        "已有伏笔:（从伏笔登记表获取）\n"
    )
    tools = ["search_cards", "get_card_content", "update_card"]

    async def execute(self, ctx: SkillContext, **kwargs) -> SkillResult:
        from app.db.models import ForeshadowItem
        from sqlmodel import select

        open_foreshadows = []
        if ctx.session:
            stmt = (
                select(ForeshadowItem)
                .where(ForeshadowItem.project_id == ctx.project_id)
                .where(ForeshadowItem.status == "open")
            )
            items = ctx.session.exec(stmt).all()
            open_foreshadows = [
                {"id": f.id, "title": f.title, "type": f.type, "note": f.note}
                for f in items
            ]

        prompt = ctx.user_prompt or "请帮我管理伏笔"
        return SkillResult(
            success=True,
            message=f"伏笔管理技能已激活，当前有 {len(open_foreshadows)} 个未回收伏笔",
            data={"skill": self.name, "prompt": prompt, "open_foreshadows": open_foreshadows},
        )