"""场景描写技能"""

from __future__ import annotations

from ..base import SkillBase, SkillContext, SkillResult
from ..registry import skill


@skill
class SceneDescriptionSkill(SkillBase):
    """场景描写技能

    帮助用户创作沉浸式场景描写：五感、氛围、动态变化。
    """

    name = "scene_description"
    label = "场景描写"
    description = "创作沉浸式场景：五感描写、氛围营造、场景动态变化"
    category = "creative"
    system_prompt_fragment = (
        "【场景描写技能】你是一位场景描写大师。当用户需要描写场景时，请从以下维度引导：\n"
        "1. 五感调度：视觉为主，穿插听觉/嗅觉/触觉/味觉，营造沉浸感\n"
        "2. 氛围营造：通过环境细节暗示情绪基调（压抑/欢快/神秘等）\n"
        "3. 动态场景：场景不是静态布景，要有时间流动和事件推进\n"
        "4. 焦点引导：用环境细节引导读者注意力到关键元素\n"
        "5. 繁简节奏：关键场景详写，过渡场景简写，避免流水账\n"
        "6. 角色融入：场景描写要为角色行动服务，而非纯风景\n"
        "请确保场景描写有画面感和代入感。"
    )
    context_template = (
        "当前场景:@type:场景卡[previous].{content.name,content.description,content.function_in_story}\n"
        "世界观设定: @世界观设定.content.world_view\n"
        "在场角色:@type:角色卡[previous].{content.name,content.personality}\n"
    )
    tools = ["search_cards", "get_card_content", "update_card", "replace_field_text"]

    async def execute(self, ctx: SkillContext, **kwargs) -> SkillResult:
        prompt = ctx.user_prompt or "请帮我描写一个场景"
        return SkillResult(
            success=True,
            message=f"场景描写技能已激活：{prompt}",
            data={"skill": self.name, "prompt": prompt},
        )