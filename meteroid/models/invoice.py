# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_note_ref import CreditNoteRef
    from .customer_ref import CustomerRef
    from .document_coupon import DocumentCoupon
    from .document_customer import DocumentCustomer
    from .document_files import DocumentFiles
    from .document_line import DocumentLine
    from .document_tax import DocumentTax
    from .dunning_status import DunningStatus
    from .e_invoicing_status import EInvoicingStatus
    from .invoice_id import InvoiceId
    from .invoice_payment import InvoicePayment
    from .invoice_ref import InvoiceRef
    from .invoice_status import InvoiceStatus
    from .invoice_type import InvoiceType
    from .payment_status import PaymentStatus
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class Invoice(BaseModel):
    """An invoice, its amounts in minor units of its currency. Lists carry what the invoice itself
    holds; `lines`, `payments` and `credit_notes` are read on a single one."""

    amount_due: int
    """`total + carried_balance - applied_credits - amount_paid`."""

    amount_paid: int
    """What payments (and credit notes cancelling its debt) settled of it."""

    applied_credits: int
    """Paid credit drawn on it, after tax."""

    auto_collection: bool
    """Whether it is charged automatically to its subscription's payment method, first and on
    each retry; `false`: never, until set back (`dunning_status: paused` while it is due)."""

    carried_balance: int
    """Debts carried in from earlier invoices, less a debt it carried to a later one."""

    coupons: list[DocumentCoupon]
    """The coupons it applied."""

    created_at: datetime
    """When it was created, as a draft or issued at once."""

    currency: str
    """ISO 4217: every amount of the invoice is in its minor units."""

    custom_properties: dict[str, t.Any]
    """Values of the tenant's invoice properties, by key."""

    customer: CustomerRef
    """The customer billed."""

    customer_details: DocumentCustomer
    """The customer as the invoice prints it."""

    discount: int
    """What coupons and discounts took off, before tax."""

    files: DocumentFiles
    """Which of its files (PDF, e-invoice XML) are ready to download."""

    id: InvoiceId
    """The invoice's id, `inv_…`."""

    invoice_date: date
    """When it is issued; a draft's, the date finalizing it today would stamp."""

    net_terms: int
    """Days it is due after it is issued."""

    payment_status: PaymentStatus
    """What is paid of it."""

    period_start: date
    """The first day its lines bill (a renewal billing usage in arrears starts on the period it
    closes), or its own date for an invoice of no period."""

    promotional_credits: int
    """Promotional credit taken off before tax."""

    status: InvoiceStatus
    """Where it is in its life."""

    subtotal: int
    """Before discounts, credit and tax."""

    tax: int
    """The tax, the sum of `taxes`."""

    tax_inclusive: bool
    """Its prices were quoted tax included. Amounts are net all the same: the tax was carved out."""

    taxes: list[DocumentTax]
    """Its tax, one entry per rate."""

    total: int
    """`subtotal - discount - promotional_credits + tax`."""

    type: InvoiceType
    """Why it was issued."""

    updated_at: datetime
    """When it last changed: any edit of a draft (its lines, its customer's details, its annexes),
    its issue, its payment, its custom properties. What `updated_after` filters on."""

    consolidated_into: InvoiceRef | None = None
    """The consolidated invoice this draft was merged into, which bills it in its place."""

    corrected_by: InvoiceRef | None = None
    """The invoice reissued in place of this one."""

    corrects: InvoiceRef | None = None
    """The invoice this one corrects (cancelled by a credit note and reissued as this one)."""

    credit_notes: list[CreditNoteRef] | None = None
    """The credit notes issued against it: `GET /api/v2/credit-notes/{id}`."""

    due_date: date | None = None
    """When it is due: `invoice_date` plus `net_terms`, unless set by hand; absent on a draft
    whose due date is computed when it is issued."""

    dunning_status: DunningStatus | None = None
    """Where the automatic charge's retries stand; read on a single invoice, absent from lists
    and outside dunning (no automatic charge failed and none is paused, or nothing is due)."""

    einvoicing_status: EInvoicingStatus | None = None
    """Whether the structured e-invoice was produced; none when e-invoicing was off."""

    finalized_at: datetime | None = None
    """When it was issued."""

    lines: list[DocumentLine] | None = None
    """Its lines, as issued; read on a single invoice, absent from lists."""

    marked_uncollectible_at: datetime | None = None
    """When it was written off."""

    memo: str | None = None
    """A note printed on the invoice."""

    next_payment_attempt_at: datetime | None = None
    """When the automatic charge is retried next, as the dunning policy plans it; absent once
    none is planned."""

    number: str | None = None
    """Its number as printed, from the invoicing entity's sequence when it is finalized; absent
    until then, and on an invoice closed or voided without being finalized."""

    paid_at: datetime | None = None
    """When it was paid in full."""

    payment_attempt_count: int | None = None
    """The automatic charges that failed so far (the customer's own attempts are not counted);
    read on a single invoice, absent from lists."""

    payments: list[InvoicePayment] | None = None
    """Its payments and refunds, by when they were processed (those not processed yet first)."""

    period_end: date | None = None
    """The day after the last its lines bill, exclusive (`[period_start, period_end)`); absent on
    an invoice of no period. Dates are UTC days."""

    purchase_order: str | None = None
    """The customer's purchase order number, printed on the invoice."""

    reference: str | None = None
    """The payment reference a transfer quotes: the number's letters and digits, set when it is
    finalized."""

    subscription: SubscriptionRef | None = None
    """The subscription it bills; absent on a one-off invoice."""

    voided_at: datetime | None = None
    """When it was voided."""
