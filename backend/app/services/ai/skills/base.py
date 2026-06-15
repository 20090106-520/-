"""技能基类与上下文定义"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from pydantic import BaseModel


class SkillResult(BaseModel):
    """技能执行结果"""

    success: bool = True
    message: str = ""
    data: Dict[str, Any] = {}
    artifacts: List[Dict[str, Any]] = []


@dataclass
class SkillContext:
    """技能执行上下文"""

    session: Any
    project_id: int
    card_id: Optional[int] = None
    user_prompt: str = ""
    variables: Dict[str, Any] = field(default_factory=dict)


class SkillBase(ABC):
    """技能基类

    子类需实现：
    - name: 技能唯一标识
    - label: 显示名称
    - description: 技能描述
    - category: 分类（writing / analysis / management / creative）
    - execute(): 执行逻辑
    """

    name: str = ""
    label: str = ""
    description: str = ""
    category: str = "writing"
    system_prompt_fragment: str = ""
    context_template: Optional[str] = None
    tools: List[str] = []

    @abstractmethod
    async def execute(self, ctx: SkillContext, **kwargs) -> SkillResult:
        """执行技能"""
        ...

    def get_system_prompt_fragment(self) -> str:
        """获取注入到 Agent 系统提示词中的片段"""
        return self.system_prompt_fragment

    def get_tool_names(self) -> List[str]:
        """获取该技能需要的工具列表"""
        return self.tools

    def to_dict(self) -> Dict[str, Any]:
        """序列化为字典"""
        return {
            "name": self.name,
            "label": self.label,
            "description": self.description,
            "category": self.category,
            "system_prompt_fragment": self.system_prompt_fragment,
            "context_template": self.context_template,
            "tools": self.tools,
        }