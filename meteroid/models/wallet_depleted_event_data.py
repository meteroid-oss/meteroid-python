# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .wallet import Wallet


@dataclasses.dataclass(kw_only=True)
class WalletDepletedEventData(BaseModel):
    """A wallet's balance reached zero."""

    customer: CustomerRef

    wallet: Wallet
    """The wallet, as `GET /customers/{id}/wallets/{wallet}` reads it."""
