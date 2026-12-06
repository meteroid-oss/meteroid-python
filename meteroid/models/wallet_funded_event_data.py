# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_credit_grant import CustomerCreditGrant
    from .customer_ref import CustomerRef
    from .grant_source import GrantSource
    from .ledger_entry import LedgerEntry
    from .wallet import Wallet


@dataclasses.dataclass(kw_only=True)
class WalletFundedEventData(BaseModel):
    """Credit added to a wallet: a purchase, a top-up, a plan's credit, a coupon, a credit note, a
    grant by hand, or what a voided invoice gave back."""

    credit_grant: CustomerCreditGrant
    """The grant credited, as `GET /customers/{id_or_external_id}/credit-grants/{id}` reads it."""

    customer: CustomerRef

    ledger_entry: LedgerEntry
    """The movement, as `GET /customers/{id}/credit-ledger` lists it."""

    source: GrantSource
    """Why the credit came in: the grant's source, or what gave a draw back (`credit_note`;
    `adjustment` for a voided invoice, or a usage settlement returning what it drew)."""

    wallet: Wallet
    """The wallet after the movement, as `GET /customers/{id}/wallets/{wallet}` reads it."""
