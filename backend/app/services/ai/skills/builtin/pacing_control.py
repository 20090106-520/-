"""节奏控制技能"""

from __future__ import annotations

from ..base import SkillBase, SkillContext, SkillResult
from ..registry import skill


@skill
class PacingControlSkill(SkillBase):
    """节奏控制技能

    帮助用户把控叙事节奏：紧张与舒缓的交替、信息释放节奏。
    """

    name = "pacing_control"
    label = "节奏控制"
    description = "把控叙事节奏：紧张舒缓交替、信息释放节奏、章节节奏"
    category = "analysis"
    system_prompt_fragment = (
        "【节奏控制技能】你是一位叙事节奏专家。当用户需要调整节奏时，请从以下维度引导：\n"
        "1. 宏观节奏：全书/卷的起承转合节奏\n"
        "2. 章节节奏：每章内的紧张-舒缓呼吸\n"
        "3. 信息释放：关键信息的揭示时机与方式\n"
        "4. 冲突升级：冲突的层层递进，避免平淡或过度密集\n"
        "5. 过渡技巧：场景/时间/视角切换的自然过渡\n"
        "6. 高潮设计：高潮前的蓄力→爆发→余波\n"
        "请确保叙事节奏有呼吸感，读者始终有翻页的欲望。"
    )
    context_template = (
        "当前阶段大纲:@type:阶段大纲[previous].{content.stage_name,content.overview}\n"
        "最近章节:@type:章节正文[previous:3].{content.title,content.chapter_number}\n"
        "分卷主线:@type:分卷大纲[previous].{content.main_target}\n"
    )
    tools = ["search_cards", "get_card_content", "update_card"]

    async def execute(self, ctx: SkillContext, **kwargs) -> SkillResult:
        prompt = ctx.user_prompt or "请帮我分析节奏"
        return SkillResult(
            success=True,
            message=f"节奏控制技能已激活：{prompt}",
            data={"skill": self.name, "prompt": prompt},
        )