# this file is @generated
import typing as t

from ..serialization import StrEnum


class GrantSource(StrEnum):
    """Where the credit came from. `purchase` covers top-ups and paid credit packs; `adjustment` is
    returned by a negative or voided invoice; `migrated` is the balance from before credit
    grants; `overpayment` is money collected above an invoice's amount."""

    MANUAL = "manual"
    PURCHASE = "purchase"
    PLAN = "plan"
    CREDIT_NOTE = "credit_note"
    ADJUSTMENT = "adjustment"
    MIGRATED = "migrated"
    ROLLOVER = "rollover"
    COUPON = "coupon"
    OVERPAYMENT = "overpayment"


GrantSourceLiteral: t.TypeAlias = t.Literal[
    "manual",
    "purchase",
    "plan",
    "credit_note",
    "adjustment",
    "migrated",
    "rollover",
    "coupon",
    "overpayment",
]
"""The values of :class:`GrantSource`, which arguments take as plain strings too."""
