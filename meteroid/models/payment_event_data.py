# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .invoice_payment import InvoicePayment
    from .invoice_ref import InvoiceRef


@dataclasses.dataclass(kw_only=True)
class PaymentEventData(BaseModel):
    """A payment's outcome (refunded, reversed, reinstated, failed): the payment as its invoice lists
    it, and the invoice when it pays one."""

    payment: InvoicePayment

    invoice: InvoiceRef | None = None
    """Absent for a payment of no invoice (a top-up, a checkout)."""
