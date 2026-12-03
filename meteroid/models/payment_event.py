# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_note_id import CreditNoteId
    from .decline_kind import DeclineKind
    from .event_id import EventId
    from .event_type import EventType
    from .invoice_id import InvoiceId
    from .payment_status_enum import PaymentStatusEnum
    from .payment_transaction_id import PaymentTransactionId
    from .payment_type_enum import PaymentTypeEnum
    from .refund_mode import RefundMode
    from .reversal_kind import ReversalKind


@dataclasses.dataclass(kw_only=True)
class PaymentEvent(BaseModel):
    """The `PaymentEvent` object."""

    amount: int

    amount_refunded: int

    amount_reversed: int

    currency: str

    payment_type: PaymentTypeEnum

    status: PaymentStatusEnum

    transaction_id: PaymentTransactionId

    id: EventId

    timestamp: datetime

    type: EventType

    amount_disputed: int | None = None
    """The part of `amount_reversed` lost to disputes or chargebacks: the invoice stays paid."""

    amount_reversed_excess: int | None = None
    """What the provider withdrew above what the payment still held (refunded before); never
    applied to the invoice or credit. Contest it with the provider."""

    credit_note_id: CreditNoteId | None = None

    decline_kind: DeclineKind | None = None

    error: str | None = None

    invoice_id: InvoiceId | None = None

    parent_transaction_id: PaymentTransactionId | None = None

    processed_at: datetime | None = None

    provider_transaction_id: str | None = None

    refund_mode: RefundMode | None = None

    reversal_kind: ReversalKind | None = None
