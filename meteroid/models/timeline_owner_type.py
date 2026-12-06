# this file is @generated
import typing as t

from ..serialization import StrEnum


class TimelineOwnerType(StrEnum):
    """What a timeline entry is of."""

    PHASE = "phase"
    ITEM = "item"
    RENEWAL = "renewal"


TimelineOwnerTypeLiteral: t.TypeAlias = t.Literal["phase", "item", "renewal"]
"""The values of :class:`TimelineOwnerType`, which arguments take as plain strings too."""
