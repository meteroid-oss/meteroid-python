# this file is @generated
import typing as t

from ..serialization import StrEnum


class PaymentState(StrEnum):
    """Where a payment is: `ready`, to be sent to the provider; `pending`, waiting for the provider;
    `settled`; `cancelled`; `failed`; `refunded`, settled then wholly clawed back (a refund, a
    chargeback, a lost dispute)."""

    READY = "ready"
    PENDING = "pending"
    SETTLED = "settled"
    CANCELLED = "cancelled"
    FAILED = "failed"
    REFUNDED = "refunded"


PaymentStateLiteral: t.TypeAlias = t.Literal[
    "ready", "pending", "settled", "cancelled", "failed", "refunded"
]
"""The values of :class:`PaymentState`, which arguments take as plain strings too."""
