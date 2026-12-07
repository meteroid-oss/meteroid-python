# this file is @generated
import typing as t

from ..serialization import StrEnum


class OnDecrease(StrEnum):
    """When a decrease of a subscription's count takes effect: `at_period_end` (the default), the
    count billed until the next renewal; `immediately`, the unused time given back."""

    AT_PERIOD_END = "at_period_end"
    IMMEDIATELY = "immediately"


OnDecreaseLiteral: t.TypeAlias = t.Literal["at_period_end", "immediately"]
"""The values of :class:`OnDecrease`, which arguments take as plain strings too."""
