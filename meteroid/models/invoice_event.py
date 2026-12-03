# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_id import CustomerId
    from .event_id import EventId
    from .event_type import EventType
    from .invoice_id import InvoiceId
    from .invoice_status import InvoiceStatus


@dataclasses.dataclass(kw_only=True)
class InvoiceEvent(BaseModel):
    """The `InvoiceEvent` object."""

    created_at: datetime

    currency: str

    custom_properties: t.Any
    """User-defined custom property values, keyed by definition key."""

    customer_id: CustomerId

    invoice_id: InvoiceId

    settled_by_credit_notes: bool
    """On `invoice.paid`: true when finalized credit notes, not a payment, settled the invoice's
    whole total. Nothing was collected, so it books no cash. False on every other event."""

    status: InvoiceStatus

    tax_amount: int

    total: int

    id: EventId

    timestamp: datetime

    type: EventType

    consolidated_into_invoice_id: InvoiceId | None = None
    """Set on `invoice.consolidated`: the parent invoice this one was merged into."""

    invoice_number: str | None = None
    """Absent while the invoice is a draft — the number is assigned at finalization."""

    parent_invoice_id: InvoiceId | None = None
    """Set on a corrective invoice: the cancelled invoice this one replaces
    ("cancels and replaces"). The original is credited in full by a credit note."""
