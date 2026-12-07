# this file is @generated
import typing as t

from ..serialization import StrEnum


class PaymentStatus(StrEnum):
    """What is paid of an invoice: `unpaid`, `partially_paid`, `paid`; `errored`, its last payment
    failed; `processing`, a payment is accepted by the provider, not settled yet (direct debit);
    `carried`, below the minimum charge, owed on the customer's next invoice and paid with it."""

    UNPAID = "unpaid"
    PARTIALLY_PAID = "partially_paid"
    PAID = "paid"
    ERRORED = "errored"
    PROCESSING = "processing"
    CARRIED = "carried"


PaymentStatusLiteral: t.TypeAlias = t.Literal[
    "unpaid", "partially_paid", "paid", "errored", "processing", "carried"
]
"""The values of :class:`PaymentStatus`, which arguments take as plain strings too."""
