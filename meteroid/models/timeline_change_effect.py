# this file is @generated
import typing as t

from ..serialization import StrEnum


class TimelineChangeEffect(StrEnum):
    """What a change does to an entry of the timeline."""

    KEPT = "kept"
    INACTIVE = "inactive"
    PRORATED = "prorated"
    DROPPED = "dropped"
    SWITCH_REPLACED = "switch_replaced"


TimelineChangeEffectLiteral: t.TypeAlias = t.Literal[
    "kept", "inactive", "prorated", "dropped", "switch_replaced"
]
"""The values of :class:`TimelineChangeEffect`, which arguments take as plain strings too."""
