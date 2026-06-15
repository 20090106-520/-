"""技能调用节点

在工作流中调用 Agent 技能，将技能的系统提示词片段和工具注入到 LLM 调用中。
"""

from typing import Any, Dict, List, Optional, AsyncIterator
from pydantic import BaseModel, Field
from loguru import logger

from ...registry import register_node
from ..base import BaseNode
from app.services.ai.skills.registry import get_skill, get_all_skills
from app.services.ai.skills.base import SkillContext, SkillResult
from app.services.ai.core.chat_model_factory import build_chat_model
from langchain_core.messages import HumanMessage, SystemMessage


class SkillInvokeInput(BaseModel):
    """技能调用输入"""

    skill_name: str = Field(..., description="技能名称标识")
    user_prompt: str = Field(..., description="用户指令/创作要求")
    project_id: Optional[int] = Field(None, description="项目ID")
    card_id: Optional[int] = Field(None, description="关联卡片ID")
    llm_config_id: int = Field(..., description="LLM 配置 ID", gt=0)
    temperature: float = Field(0.7, description="温度参数", ge=0.0, le=2.0)
    max_tokens: Optional[int] = Field(None, description="最大生成 token 数", gt=0)
    timeout: int = Field(60, description="超时时间（秒）", gt=0)
    extra_variables: Dict[str, Any] = Field(default_factory=dict, description="额外变量")


class SkillInvokeOutput(BaseModel):
    """技能调用输出"""

    response: str = Field(..., description="技能执行结果文本")
    skill_name: str = Field(..., description="调用的技能名称")
    skill_data: Dict[str, Any] = Field(default_factory=dict, description="技能返回数据")
    usage: Dict[str, Any] = Field(default_factory=dict, description="Token 使用统计")


@register_node
class SkillInvokeNode(BaseNode[SkillInvokeInput, SkillInvokeOutput]):
    """技能调用节点"""

    node_type = "Skill.Invoke"
    category = "ai"
    label = "技能调用"
    description = "调用 Agent 技能，注入技能专属提示词和工具"

    input_model = SkillInvokeInput
    output_model = SkillInvokeOutput

    async def execute(self, input_data: SkillInvokeInput) -> AsyncIterator[SkillInvokeOutput]:
        """执行技能调用"""

        skill_instance = get_skill(input_data.skill_name)
        if not skill_instance:
            available = [s.name for s in get_all_skills()]
            raise ValueError(
                f"技能 '{input_data.skill_name}' 不存在。可用技能: {available}"
            )

        logger.info(
            f"[Skill.Invoke] 调用技能: {input_data.skill_name}, "
            f"prompt长度: {len(input_data.user_prompt)}"
        )

        # 1. 执行技能逻辑（获取技能数据）
        ctx = SkillContext(
            session=self.context.session,
            project_id=input_data.project_id or -1,
            card_id=input_data.card_id,
            user_prompt=input_data.user_prompt,
            variables=input_data.extra_variables,
        )
        skill_result: SkillResult = await skill_instance.execute(ctx)

        # 2. 构建增强的系统提示词（技能片段 + 原始提示词）
        skill_fragment = skill_instance.get_system_prompt_fragment()
        system_prompt = skill_fragment if skill_fragment else "你是一个专业的写作助手。"

        # 3. 调用 LLM
        model = build_chat_model(
            session=self.context.session,
            llm_config_id=input_data.llm_config_id,
            temperature=input_data.temperature,
            max_tokens=input_data.max_tokens,
            timeout=input_data.timeout,
        )

        messages = [SystemMessage(content=system_prompt)]
        if skill_result.message:
            messages.append(HumanMessage(content=f"技能上下文：{skill_result.message}\n\n用户要求：{input_data.user_prompt}"))
        else:
            messages.append(HumanMessage(content=input_data.user_prompt))

        response = await model.ainvoke(messages)
        response_text = ""
        if hasattr(response, "content"):
            payload = response.content
            if isinstance(payload, list):
                parts = []
                for block in payload:
                    if isinstance(block, dict) and block.get("type") == "text":
                        parts.append(str(block.get("text", "")))
                    elif isinstance(block, str):
                        parts.append(block)
                response_text = "".join(parts)
            else:
                response_text = str(payload)
        else:
            response_text = str(response)

        usage = {}
        if hasattr(response, "usage_metadata"):
            usage = response.usage_metadata
        elif hasattr(response, "response_metadata"):
            meta = response.response_metadata
            if isinstance(meta, dict):
                usage = meta.get("usage", {})

        logger.info(f"[Skill.Invoke] 技能 {input_data.skill_name} 调用完成")

        yield SkillInvokeOutput(
            response=response_text,
            skill_name=input_data.skill_name,
            skill_data=skill_result.data,
            usage=usage,
        )


class SkillListInput(BaseModel):
    """技能列表输入"""

    category: Optional[str] = Field(None, description="按分类筛选")


class SkillListOutput(BaseModel):
    """技能列表输出"""

    skills: List[Dict[str, Any]] = Field(default_factory=list, description="技能列表")
    count: int = Field(0, description="技能数量")


@register_node
class SkillListNode(BaseNode[SkillListInput, SkillListOutput]):
    """技能列表节点"""

    node_type = "Skill.List"
    category = "ai"
    label = "技能列表"
    description = "获取所有可用的 Agent 技能列表"

    input_model = SkillListInput
    output_model = SkillListOutput

    async def execute(self, input_data: SkillListInput) -> AsyncIterator[SkillListOutput]:
        """获取技能列表"""

        from app.services.ai.skills.registry import get_skills_by_category

        if input_data.category:
            skills = get_skills_by_category(input_data.category)
        else:
            skills = get_all_skills()

        yield SkillListOutput(
            skills=[s.to_dict() for s in skills],
            count=len(skills),
        )