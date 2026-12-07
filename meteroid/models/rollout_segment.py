# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutSegment(StrEnum):
    """`sales_led` for a subscription a person sold (its reasons say how), else `self_serve`."""

    SELF_SERVE = "self_serve"
    SALES_LED = "sales_led"


RolloutSegmentLiteral: t.TypeAlias = t.Literal["self_serve", "sales_led"]
"""The values of :class:`RolloutSegment`, which arguments take as plain strings too."""
