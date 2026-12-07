# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_note_ref import CreditNoteRef
    from .payment_state import PaymentState
    from .payment_transaction_id import PaymentTransactionId
    from .payment_type import PaymentType
    from .reversal_kind import ReversalKind


@dataclasses.dataclass(kw_only=True)
class InvoicePayment(BaseModel):
    """A payment of the invoice, or a refund from one."""

    amount: int
    """In minor units."""

    amount_disputed: int
    """Of `amount_reversed`, what disputes took, in minor units: the invoice stays paid."""

    amount_refunded: int
    """Given back voluntarily, in minor units: the invoice stays paid, the refund's credit note
    reduces it."""

    amount_reversed: int
    """Clawed back (chargeback, recall, lost dispute), in minor units."""

    currency: str
    """ISO 4217, the invoice's."""

    id: PaymentTransactionId
    """The payment's id: `POST /invoices/{id}/payments/{payment_id}/reverse` names it."""

    status: PaymentState
    """Where it is."""

    type: PaymentType
    """A payment, or a refund from one."""

    credit_note: CreditNoteRef | None = None
    """The credit note a refund was drawn against."""

    error: str | None = None
    """Why it failed."""

    processed_at: datetime | None = None
    """When the provider processed it, or when a payment recorded by hand was received; absent
    while it is not processed."""

    reference: str | None = None
    """The provider's id of it, or the reference a payment recorded by hand was given."""

    refunds_payment: PaymentTransactionId | None = None
    """A refund's payment: the payment it gives money back from."""

    reversal_kind: ReversalKind | None = None
    """Why it was clawed back; absent on a payment never reversed."""

    reversal_reason: str | None = None
    """The reason given when it was reversed."""
