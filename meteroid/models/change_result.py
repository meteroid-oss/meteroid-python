# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .change_checkout import ChangeCheckout
    from .change_status import ChangeStatus
    from .credit_note_ref import CreditNoteRef
    from .invoice_ref import InvoiceRef
    from .scheduled_event_id import ScheduledEventId
    from .subscription import Subscription


@dataclasses.dataclass(kw_only=True)
class ChangeResult(BaseModel):
    """A change made."""

    credit_notes: list[CreditNoteRef]
    """Credit notes the change issued."""

    effective_date: date
    """The day it took or takes effect."""

    invoices: list[InvoiceRef]
    """Invoices the change issued."""

    status: ChangeStatus
    """Where the change stands."""

    awaiting_payment: InvoiceRef | None = None
    """The invoice whose payment applies a `pending_payment` change."""

    checkout: ChangeCheckout | None = None
    """The checkout selling a `checkout_required` change."""

    scheduled_change: ScheduledEventId | None = None
    """The scheduled change, revocable until its date."""

    subscription: Subscription | None = None
    """The subscription once changed; left out when it cannot be read back in v2 (data API v2
    does not express, read with API v1): the change is made all the same."""
