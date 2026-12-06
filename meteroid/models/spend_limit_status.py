# this file is @generated
import typing as t

from ..serialization import StrEnum


class SpendLimitStatus(StrEnum):
    """Where the spend stands against the limit."""

    MEASURING = "measuring"
    OK = "ok"
    WARNING = "warning"
    REACHED = "reached"
    INACTIVE = "inactive"


SpendLimitStatusLiteral: t.TypeAlias = t.Literal[
    "measuring", "ok", "warning", "reached", "inactive"
]
"""The values of :class:`SpendLimitStatus`, which arguments take as plain strings too."""
