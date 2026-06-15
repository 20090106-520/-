"""情节编织技能"""

from __future__ import annotations

from ..base import SkillBase, SkillContext, SkillResult
from ..registry import skill


@skill
class PlotWeavingSkill(SkillBase):
    """情节编织技能

    帮助用户编织复杂而连贯的情节线：主线、辅线、暗线的交织与收束。
    """

    name = "plot_weaving"
    label = "情节编织"
    description = "编织复杂情节线：主线辅线交织、伏笔回收、冲突升级"
    category = "writing"
    system_prompt_fragment = (
        "【情节编织技能】你是一位情节架构大师。当用户需要设计或优化情节时，请从以下维度引导：\n"
        "1. 主线推进：核心冲突的升级与解决节奏\n"
        "2. 辅线穿插：与主线的呼应/对比/补充关系\n"
        "3. 暗线布局：隐藏线索的埋设与揭示时机\n"
        "4. 冲突层次：外部冲突→关系冲突→内心冲突\n"
        "5. 节奏控制：紧张-舒缓的呼吸感\n"
        "6. 因果链条：每个事件都有前因后果，避免机械降神\n"
        "请确保情节环环相扣，读者始终有期待感。"
    )
    context_template = (
        "故事大纲:@故事大纲.content.overview\n"
        "分卷主线:@type:分卷大纲[previous].{content.main_target,content.branch_line}\n"
        "当前阶段大纲:@type:阶段大纲[previous].{content.stage_name,content.overview}\n"
        "角色行动:@type:阶段大纲[previous].{content.character_action_list}\n"
    )
    tools = ["search_cards", "get_card_content", "update_card", "modify_card_field"]

    async def execute(self, ctx: SkillContext, **kwargs) -> SkillResult:
        prompt = ctx.user_prompt or "请帮我编织情节"
        return SkillResult(
            success=True,
            message=f"情节编织技能已激活：{prompt}",
            data={"skill": self.name, "prompt": prompt},
        )