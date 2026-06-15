"""对话创作技能"""

from __future__ import annotations

from ..base import SkillBase, SkillContext, SkillResult
from ..registry import skill


@skill
class DialogueCraftingSkill(SkillBase):
    """对话创作技能

    帮助用户创作有角色辨识度的对话：语气、潜台词、冲突。
    """

    name = "dialogue_crafting"
    label = "对话创作"
    description = "创作有角色辨识度的对话：语气风格、潜台词、对话冲突"
    category = "creative"
    system_prompt_fragment = (
        "【对话创作技能】你是一位对话创作专家。当用户需要写对话时，请从以下维度引导：\n"
        "1. 角色语气：每个角色有独特的说话方式（用词/句式/口头禅）\n"
        "2. 潜台词设计：角色说的≠角色想的，通过暗示制造张力\n"
        "3. 对话冲突：每段对话都应有目的/分歧/信息差\n"
        "4. 信息节奏：通过对话自然释放信息，避免说明式对话\n"
        "5. 动作穿插：对话中穿插角色的小动作/表情/环境反应\n"
        "6. 留白技巧：有时不说比说更有力\n"
        "请确保对话推动情节发展，每句话都有存在价值。"
    )
    context_template = (
        "对话角色:@type:角色卡[previous].{content.name,content.personality,content.core_drive}\n"
        "角色关系:@type:组织卡[previous].{content.relationship}\n"
        "当前场景:@type:场景卡[previous].{content.name,content.description}\n"
    )
    tools = ["search_cards", "get_card_content", "replace_field_text"]

    async def execute(self, ctx: SkillContext, **kwargs) -> SkillResult:
        prompt = ctx.user_prompt or "请帮我写一段对话"
        return SkillResult(
            success=True,
            message=f"对话创作技能已激活：{prompt}",
            data={"skill": self.name, "prompt": prompt},
        )