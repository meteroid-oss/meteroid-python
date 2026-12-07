# this file is @generated
import typing as t

from ..serialization import StrEnum


class TopUpStatus(StrEnum):
    """Where a top-up stands: `succeeded` (paid, the credit granted), `pending` (the charge is
    settling), `requires_customer_action` (the customer authenticates or pays at `checkout_url`)
    or `awaiting_payment` (the invoice is issued; the credit is granted once it is paid)."""

    SUCCEEDED = "succeeded"
    PENDING = "pending"
    REQUIRES_CUSTOMER_ACTION = "requires_customer_action"
    AWAITING_PAYMENT = "awaiting_payment"


TopUpStatusLiteral: t.TypeAlias = t.Literal[
    "succeeded", "pending", "requires_customer_action", "awaiting_payment"
]
"""The values of :class:`TopUpStatus`, which arguments take as plain strings too."""
