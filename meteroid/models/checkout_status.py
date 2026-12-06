# this file is @generated
import typing as t

from ..serialization import StrEnum


class CheckoutStatus(StrEnum):
    """Where a checkout stands: `created` waiting for the customer; `awaiting_payment` paid and being
    confirmed, or failed and open to a retry; `completed` paid, its subscription created;
    `expired` past its `expires_at` unpaid; `cancelled` cancelled before it was paid."""

    CREATED = "created"
    AWAITING_PAYMENT = "awaiting_payment"
    COMPLETED = "completed"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


CheckoutStatusLiteral: t.TypeAlias = t.Literal[
    "created", "awaiting_payment", "completed", "expired", "cancelled"
]
"""The values of :class:`CheckoutStatus`, which arguments take as plain strings too."""
