# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_credit_grant import CustomerCreditGrant
    from .customer_ref import CustomerRef
    from .event_actor import EventActor
    from .ledger_entry import LedgerEntry
    from .wallet import Wallet


@dataclasses.dataclass(kw_only=True)
class WalletDebitedEventData(BaseModel):
    """Credit leaving a wallet: applied to an invoice, taken back by a credit note, or removed by hand."""

    credit_grant: CustomerCreditGrant
    """The grant the credit left, as `GET /customers/{id_or_external_id}/credit-grants/{id}` reads it."""

    customer: CustomerRef

    ledger_entry: LedgerEntry
    """The movement, as `GET /customers/{id}/credit-ledger` lists it."""

    reason: str
    """Why the credit left, as it was recorded."""

    wallet: Wallet
    """The wallet after the movement, as `GET /customers/{id}/wallets/{wallet}` reads it."""

    actor: EventActor | None = None
    """Who removed it by hand."""
