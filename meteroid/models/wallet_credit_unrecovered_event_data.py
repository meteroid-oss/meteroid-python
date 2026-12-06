# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_note_ref import CreditNoteRef
    from .customer_ref import CustomerRef
    from .invoice_ref import InvoiceRef
    from .payment_transaction_id import PaymentTransactionId
    from .wallet import Wallet


@dataclasses.dataclass(kw_only=True)
class WalletCreditUnrecoveredEventData(BaseModel):
    """Credit bought was spent when its money came back (a reversed payment, a refund): part of it
    could not be taken back. Amounts in minor units of the wallet."""

    cause: str

    credit_taken_back: int

    credit_unrecovered: int

    credit_unrecovered_total: int
    """What stays unrecovered of this money, every notice of it counted."""

    customer: CustomerRef

    wallet: Wallet
    """The wallet, as `GET /customers/{id}/wallets/{wallet}` reads it."""

    credit_note: CreditNoteRef | None = None

    invoice: InvoiceRef | None = None

    payment: PaymentTransactionId | None = None
