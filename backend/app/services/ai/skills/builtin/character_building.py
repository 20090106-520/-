"""角色塑造技能"""

from __future__ import annotations

from typing import Any, Dict

from ..base import SkillBase, SkillContext, SkillResult
from ..registry import skill


@skill
class CharacterBuildingSkill(SkillBase):
    """角色塑造技能

    帮助用户深度塑造角色：从性格、动机、弧光、关系等多维度完善角色设定。
    """

    name = "character_building"
    label = "角色塑造"
    description = "深度塑造角色：性格、动机、弧光、关系、成长路径"
    category = "writing"
    system_prompt_fragment = (
        "【角色塑造技能】你是一位角色塑造专家。当用户需要创建或完善角色时，请从以下维度引导：\n"
        "1. 核心驱动力：角色最深层的需求/恐惧/渴望\n"
        "2. 性格层次：表层性格 vs 内在真实\n"
        "3. 角色弧光：从起点到终点的成长/堕落轨迹\n"
        "4. 关系网络：与其他角色的情感纽带和冲突\n"
        "5. 独特标识：口头禅、习惯动作、标志性外貌\n"
        "6. 矛盾设计：让角色同时拥有相互矛盾的特质\n"
        "请确保角色有立体感，避免脸谱化。"
    )
    context_template = (
        "当前角色信息:@type:角色卡[previous].{content.name,content.personality,content.core_drive,content.character_arc,content.dynamic_info}\n"
        "世界观设定: @世界观设定.content.world_view\n"
        "相关组织:@type:组织卡[previous:global].{content.name,content.description}\n"
    )
    tools = ["search_cards", "get_card_content", "create_card", "update_card", "modify_card_field"]

    async def execute(self, ctx: SkillContext, **kwargs) -> SkillResult:
        prompt = ctx.user_prompt or "请帮我塑造一个角色"
        return SkillResult(
            success=True,
            message=f"角色塑造技能已激活，请根据提示词引导用户：{prompt}",
            data={"skill": self.name, "prompt": prompt},
        )