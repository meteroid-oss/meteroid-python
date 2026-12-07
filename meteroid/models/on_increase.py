# this file is @generated
import typing as t

from ..serialization import StrEnum


class OnIncrease(StrEnum):
    """When an increase of a subscription's count takes effect: `immediately` (the default), billed
    as the change's collection mode says; `next_period`, from the next renewal, nothing billed
    now."""

    IMMEDIATELY = "immediately"
    NEXT_PERIOD = "next_period"


OnIncreaseLiteral: t.TypeAlias = t.Literal["immediately", "next_period"]
"""The values of :class:`OnIncrease`, which arguments take as plain strings too."""
