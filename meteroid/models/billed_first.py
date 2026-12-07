# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .invoice_ref import InvoiceRef
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class BilledFirst(BaseModel):
    """A pending invoice billed before this one that draws on the same customer-wide credit."""

    invoice_date: date

    invoice: InvoiceRef | None = None
    """The invoice, once drafted."""

    subscription: SubscriptionRef | None = None
    """The subscription it bills."""
