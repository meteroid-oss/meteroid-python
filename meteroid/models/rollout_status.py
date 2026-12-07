# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutStatus(StrEnum):
    """The values of `RolloutStatus`; others are kept as received."""

    DRAFT = "draft"
    SCHEDULED = "scheduled"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


RolloutStatusLiteral: t.TypeAlias = t.Literal[
    "draft", "scheduled", "completed", "cancelled"
]
"""The values of :class:`RolloutStatus`, which arguments take as plain strings too."""
