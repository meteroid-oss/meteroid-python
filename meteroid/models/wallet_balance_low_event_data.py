# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .wallet import Wallet


@dataclasses.dataclass(kw_only=True)
class WalletBalanceLowEventData(BaseModel):
    """A wallet's balance (credit on account net of usage not invoiced yet) fell below one of its
    low-balance thresholds. Amounts in minor units of the wallet."""

    balance: int
    """The balance that crossed the threshold."""

    customer: CustomerRef

    threshold: int

    wallet: Wallet
    """The wallet, as `GET /customers/{id}/wallets/{wallet}` reads it."""

    shared_balance: int | None = None
    """The balance any subscription can use, when only part of `balance` is."""
