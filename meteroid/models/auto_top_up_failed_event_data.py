# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .wallet import Wallet


@dataclasses.dataclass(kw_only=True)
class AutoTopUpFailedEventData(BaseModel):
    """An automatic top-up's charge failed (`wallet.auto_top_up_failed`), or failed often enough to
    suspend it (`wallet.auto_top_up_suspended`)."""

    amount: int
    """The credit the charge would have bought, in minor units of the wallet."""

    consecutive_failures: int

    currency: str
    """The wallet's currency, or its credit unit's code."""

    customer: CustomerRef

    error: str

    wallet: Wallet
    """The wallet, with its automatic top-up, as `GET /customers/{id}/wallets/{wallet}` reads it."""

    suspended_at: datetime | None = None
