# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutKind(StrEnum):
    """The values of `RolloutKind`; others are kept as received."""

    VERSION_MOVE = "version_move"
    PLAN_MOVE = "plan_move"
    INDEXATION = "indexation"


RolloutKindLiteral: t.TypeAlias = t.Literal["version_move", "plan_move", "indexation"]
"""The values of :class:`RolloutKind`, which arguments take as plain strings too."""
