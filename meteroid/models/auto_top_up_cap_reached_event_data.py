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
class AutoTopUpCapReachedEventData(BaseModel):
    """A spending cap held back an automatic top-up. Amounts in minor units of `currency`."""

    attempted_amount: int

    cap: int

    currency: str
    """The money the cap counts (ISO 4217): the customer's currency for a credit unit wallet."""

    customer: CustomerRef

    period: str
    """The cap's period: `daily` or `monthly`."""

    period_end: datetime

    period_start: datetime

    wallet: Wallet
    """The wallet, with its automatic top-up, as `GET /customers/{id}/wallets/{wallet}` reads it."""
