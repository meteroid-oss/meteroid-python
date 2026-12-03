# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CreditBalanceExplain(BaseModel):
    """A limit counted from a credit balance: the credit in its unit the deciding subscription can
    spend, as the check read it."""

    as_of: datetime

    balance: Decimal
    """Below 0 once the subscription's usage not invoiced yet exceeds its credit (`live` only);
    the level's `remaining` never reads below 0."""

    live: bool
    """The usage not invoiced yet is taken out (Enterprise); else the balance as invoiced."""

    wallet_id: str | None = None
    """Absent without a wallet in the unit, which reads 0."""
