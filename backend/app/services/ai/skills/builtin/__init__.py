"""内置写作技能

所有技能通过 @skill 装饰器自动注册。
"""

from .character_building import CharacterBuildingSkill
from .plot_weaving import PlotWeavingSkill
from .foreshadow_management import ForeshadowManagementSkill
from .scene_description import SceneDescriptionSkill
from .dialogue_crafting import DialogueCraftingSkill
from .world_expanding import WorldExpandingSkill
from .character_skill_tree import CharacterSkillTreeSkill
from .pacing_control import PacingControlSkill

__all__ = [
    "CharacterBuildingSkill",
    "PlotWeavingSkill",
    "ForeshadowManagementSkill",
    "SceneDescriptionSkill",
    "DialogueCraftingSkill",
    "WorldExpandingSkill",
    "CharacterSkillTreeSkill",
    "PacingControlSkill",
]