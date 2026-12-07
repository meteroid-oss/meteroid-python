# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_unit_ref import CreditUnitRef
    from .invoice_ref import InvoiceRef
    from .payment_transaction_id import PaymentTransactionId
    from .top_up_status import TopUpStatus


@dataclasses.dataclass(kw_only=True)
class TopUp(BaseModel):
    """Where a top-up stands; `wallet.funded` reports its credit granted."""

    amount: int
    """Credit bought, in minor units of `currency`, or of `credit_unit` when set."""

    currency: str
    """The money it is paid in."""

    status: TopUpStatus
    """Where it stands."""

    charged_amount: int | None = None
    """Charged, tax included, in minor units of `currency`; absent until a charge is made."""

    checkout_url: str | None = None
    """Where the customer pays, while it waits for them."""

    credit_unit: CreditUnitRef | None = None
    """The credit unit bought; absent for currency credit."""

    invoice: InvoiceRef | None = None
    """The invoice documenting the purchase."""

    payment_transaction: PaymentTransactionId | None = None
    """The payment charged; absent until a charge is made."""
