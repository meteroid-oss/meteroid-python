# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_note_id import CreditNoteId
    from .credit_note_origin import CreditNoteOrigin
    from .credit_note_status import CreditNoteStatus
    from .credit_note_type import CreditNoteType
    from .customer_ref import CustomerRef
    from .document_customer import DocumentCustomer
    from .document_files import DocumentFiles
    from .document_line import DocumentLine
    from .document_tax import DocumentTax
    from .e_invoicing_status import EInvoicingStatus
    from .invoice_ref import InvoiceRef
    from .refund_status import RefundStatus
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class CreditNote(BaseModel):
    """A credit note, its amounts in minor units of its currency and negative, as it gives back.
    Lists carry what the note itself holds; `lines` are read on a single one."""

    created_at: datetime
    """When it was created."""

    credited: int
    """Of the total, what went to the customer's credit balance (positive)."""

    currency: str
    """ISO 4217, its invoice's."""

    custom_properties: dict[str, t.Any]
    """Values of the tenant's credit note properties, by key."""

    customer: CustomerRef
    """The customer credited."""

    customer_details: DocumentCustomer
    """The customer as the note prints it."""

    debt_cancelled: int
    """Of the total, the invoice's debt it cancelled (positive)."""

    files: DocumentFiles
    """Which of its files (PDF, e-invoice XML) are ready to download."""

    id: CreditNoteId
    """The credit note's id."""

    invoice: InvoiceRef
    """The invoice it credits: `GET /api/v2/invoices/{id}`."""

    number: str
    """Its number as printed."""

    origin: CreditNoteOrigin
    """Who issued it, and why."""

    refunded: int
    """Of the total, what is to be refunded in money (positive): `refund_status` says whether
    the money moved."""

    status: CreditNoteStatus
    """Where it is."""

    subtotal: int
    """Before tax."""

    tax: int
    """The tax given back."""

    taxes: list[DocumentTax]
    """Its tax, one entry per rate."""

    total: int
    """`subtotal + tax`."""

    type: CreditNoteType
    """How the credited amount goes back to the customer."""

    einvoicing_status: EInvoicingStatus | None = None
    """Whether the structured e-invoice was produced; none when e-invoicing was off."""

    finalized_at: datetime | None = None
    """When it was issued."""

    lines: list[DocumentLine] | None = None
    """Its lines, as issued; read on a single note, absent from lists."""

    memo: str | None = None
    """A note printed on it."""

    reason: str | None = None
    """Why it was issued."""

    refund_status: RefundStatus | None = None
    """Where the money of a refund note stands; read on a single note, absent from lists and on
    other notes."""

    subscription: SubscriptionRef | None = None
    """The subscription its invoice bills; absent for a one-off invoice's."""

    updated_at: datetime | None = None
    """When it last changed."""

    voided_at: datetime | None = None
    """When it was voided."""
