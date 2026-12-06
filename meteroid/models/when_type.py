# this file is @generated
import typing as t

from ..serialization import StrEnum


class WhenType(StrEnum):
    """When a change takes effect: `immediate` now, prorated; `period_end` at the end of the current
    period; `date` on `date` (cancellations only)."""

    IMMEDIATE = "immediate"
    PERIOD_END = "period_end"
    DATE = "date"


WhenTypeLiteral: t.TypeAlias = t.Literal["immediate", "period_end", "date"]
"""The values of :class:`WhenType`, which arguments take as plain strings too."""
