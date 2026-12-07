# this file is @generated
import typing as t

from ..serialization import StrEnum


class ChangeStatus(StrEnum):
    """Where a change made stands: `applied` in force; `scheduled` waiting for `effective_date` (see
    the subscription's `schedule`); `pending_payment` waiting for the payment of
    `awaiting_payment`, the invoice billing it, and applied once that invoice is paid;
    `checkout_required` not made yet, made once the customer pays `checkout`."""

    APPLIED = "applied"
    SCHEDULED = "scheduled"
    PENDING_PAYMENT = "pending_payment"
    CHECKOUT_REQUIRED = "checkout_required"


ChangeStatusLiteral: t.TypeAlias = t.Literal[
    "applied", "scheduled", "pending_payment", "checkout_required"
]
"""The values of :class:`ChangeStatus`, which arguments take as plain strings too."""
