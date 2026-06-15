"""世界观扩展技能"""

from __future__ import annotations

from ..base import SkillBase, SkillContext, SkillResult
from ..registry import skill


@skill
class WorldExpandingSkill(SkillBase):
    """世界观扩展技能

    帮助用户从核心设定出发，系统性地扩展世界观细节。
    """

    name = "world_expanding"
    label = "世界观扩展"
    description = "系统性扩展世界观：从核心设定到细节填充"
    category = "writing"
    system_prompt_fragment = (
        "【世界观扩展技能】你是一位世界观构建专家。当用户需要扩展世界观时，请从以下维度引导：\n"
        "1. 顶层架构：世界的基本规则/力量体系/文明层级\n"
        "2. 地理格局：主要区域/势力范围/关键地标\n"
        "3. 社会结构：阶层/职业/权力分配\n"
        "4. 经济体系：货币/资源/贸易路线\n"
        "5. 文化信仰：宗教/传统/禁忌\n"
        "6. 历史纵深：重大历史事件/纪元划分\n"
        "7. 内在逻辑：各设定之间的因果关联\n"
        "请确保世界观设定自洽，细节之间不矛盾。"
    )
    context_template = (
        "当前世界观:@世界观设定.content\n"
        "组织/势力:@type:组织卡[previous:global].{content.name,content.description,content.influence}\n"
        "物品体系:@type:物品卡[previous:global].{content.name,content.category,content.power_or_effect}\n"
        "概念体系:@type:概念卡[previous:global].{content.name,content.rule_definition}\n"
    )
    tools = ["search_cards", "get_card_content", "update_card", "create_card"]

    async def execute(self, ctx: SkillContext, **kwargs) -> SkillResult:
        prompt = ctx.user_prompt or "请帮我扩展世界观"
        return SkillResult(
            success=True,
            message=f"世界观扩展技能已激活：{prompt}",
            data={"skill": self.name, "prompt": prompt},
        )