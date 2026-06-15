"""角色技能树技能

为小说角色设计和管理技能/能力体系。
"""

from __future__ import annotations

from typing import Any, Dict, List

from ..base import SkillBase, SkillContext, SkillResult
from ..registry import skill


@skill
class CharacterSkillTreeSkill(SkillBase):
    """角色技能树技能

    帮助用户为角色设计和管理技能/能力体系：技能树、修为境界、能力成长。
    """

    name = "character_skill_tree"
    label = "角色技能树"
    description = "为角色设计技能/能力体系：技能树、修为境界、能力成长路径"
    category = "management"
    system_prompt_fragment = (
        "【角色技能树技能】你是一位角色能力体系设计专家。当用户需要为角色设计技能/能力时，请从以下维度引导：\n"
        "1. 技能分类：功法/武技/法术/天赋/特殊能力\n"
        "2. 技能层级：入门→小成→大成→圆满（或自定义境界）\n"
        "3. 前置关系：高级技能对低级技能的依赖\n"
        "4. 代价与限制：使用代价/冷却/副作用\n"
        "5. 成长路径：角色从弱到强的能力获取顺序\n"
        "6. 体系一致性：所有角色的能力体系遵循同一套底层规则\n"
        "请确保角色能力体系与世界观设定自洽，能力成长有节奏感。"
    )
    context_template = (
        "角色信息:@type:角色卡[previous].{content.name,content.personality,content.core_drive,content.dynamic_info}\n"
        "世界观力量体系:@世界观设定.content.world_view\n"
        "金手指/特殊能力:@金手指.content.special_abilities\n"
        "概念/规则:@type:概念卡[previous:global].{content.name,content.rule_definition,content.mastery_hint}\n"
    )
    tools = ["search_cards", "get_card_content", "update_card", "modify_card_field"]

    async def execute(self, ctx: SkillContext, **kwargs) -> SkillResult:
        prompt = ctx.user_prompt or "请帮我设计角色技能树"
        return SkillResult(
            success=True,
            message=f"角色技能树技能已激活：{prompt}",
            data={"skill": self.name, "prompt": prompt},
        )