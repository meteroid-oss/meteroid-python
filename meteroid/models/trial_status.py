# this file is @generated
import typing as t

from ..serialization import StrEnum


class TrialStatus(StrEnum):
    """Where a subscription's trial stands: `active` running; `converted` billing started;
    `cancelled` the subscription ended with it; `switched` it moved plan; `awaiting_payment`
    converted without a payment method, billing waiting for its opening invoice's payment;
    `awaiting_decision` ended with nothing billed until it is decided."""

    ACTIVE = "active"
    CONVERTED = "converted"
    CANCELLED = "cancelled"
    SWITCHED = "switched"
    AWAITING_PAYMENT = "awaiting_payment"
    AWAITING_DECISION = "awaiting_decision"


TrialStatusLiteral: t.TypeAlias = t.Literal[
    "active",
    "converted",
    "cancelled",
    "switched",
    "awaiting_payment",
    "awaiting_decision",
]
"""The values of :class:`TrialStatus`, which arguments take as plain strings too."""
