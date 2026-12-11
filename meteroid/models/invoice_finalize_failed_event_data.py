# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .invoice_finalize_failure_reason import InvoiceFinalizeFailureReason
    from .invoice_ref import InvoiceRef
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class InvoiceFinalizeFailedEventData(BaseModel):
    """A draft could not be issued automatically (`invoice.finalize_failed`), sent once as it starts
    failing: it is retried, and issued once what failed it is fixed."""

    customer: CustomerRef

    error: str
    """What to fix, fit to show a user."""

    failed_at: datetime

    invoice: InvoiceRef

    reason: InvoiceFinalizeFailureReason

    subscription: SubscriptionRef | None = None
