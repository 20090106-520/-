"""技能注册表

使用装饰器自动注册技能，与工作流节点注册机制对齐。
"""

from __future__ import annotations

from typing import Dict, List, Optional, Type

from loguru import logger

from .base import SkillBase

_SKILL_REGISTRY: Dict[str, SkillBase] = {}


def skill(cls: Type[SkillBase]) -> Type[SkillBase]:
    """类装饰器：注册技能

    用法：
        @skill
        class CharacterBuildingSkill(SkillBase):
            name = "character_building"
            ...
    """
    if not issubclass(cls, SkillBase):
        raise TypeError(f"@skill must be used on SkillBase subclass, got {cls}")

    instance = cls()
    skill_name = instance.name
    if not skill_name:
        raise ValueError(f"Skill class {cls.__name__} must define 'name'")

    _SKILL_REGISTRY[skill_name] = instance
    logger.debug(f"[技能注册] {skill_name} ({instance.category}) -> {cls.__name__}")
    return cls


def get_skill(name: str) -> Optional[SkillBase]:
    """获取技能实例"""
    return _SKILL_REGISTRY.get(name)


def get_all_skills() -> List[SkillBase]:
    """获取所有已注册技能"""
    return list(_SKILL_REGISTRY.values())


def get_skills_by_category(category: str) -> List[SkillBase]:
    """按分类获取技能"""
    return [s for s in _SKILL_REGISTRY.values() if s.category == category]


class SkillRegistry:
    """技能注册表包装类"""

    def has_skill(self, name: str) -> bool:
        return name in _SKILL_REGISTRY

    def get(self, name: str) -> Optional[SkillBase]:
        return _SKILL_REGISTRY.get(name)

    def list_skills(self) -> List[str]:
        return list(_SKILL_REGISTRY.keys())


def discover_skills():
    """记录已注册的技能数量"""
    logger.info(f"[技能发现] 已加载 {len(_SKILL_REGISTRY)} 个技能")
    categories = {}
    for s in _SKILL_REGISTRY.values():
        categories[s.category] = categories.get(s.category, 0) + 1
    for cat, count in categories.items():
        logger.debug(f"  - {cat}: {count} 个技能")