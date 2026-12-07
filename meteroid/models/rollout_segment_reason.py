# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutSegmentReason(StrEnum):
    """The values of `RolloutSegmentReason`; others are kept as received."""

    QUOTE = "quote"
    OPERATOR = "operator"
    SALES_LED_PLAN = "sales_led_plan"
    CONTRACT = "contract"
    NEGOTIATED = "negotiated"
    OWNER = "owner"


RolloutSegmentReasonLiteral: t.TypeAlias = t.Literal[
    "quote", "operator", "sales_led_plan", "contract", "negotiated", "owner"
]
"""The values of :class:`RolloutSegmentReason`, which arguments take as plain strings too."""
