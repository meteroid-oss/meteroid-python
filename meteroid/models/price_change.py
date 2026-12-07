# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .price_change_line import PriceChangeLine


@dataclasses.dataclass(kw_only=True)
class PriceChange(BaseModel):
    """A rollout's price change on a subscription: its date, its prices before and after, and a
    billing period's recurring amount before and after (coupons taken off, usage aside)."""

    currency: str
    """ISO 4217: the prices' and the amounts'."""

    effective_date: date
    """When the whole change is in force: a renewal, or a contract's term end."""

    lines: list[PriceChangeLine]

    period_months: int
    """Months in the billing period the amounts are of."""

    rollout: str
    """The rollout's id."""

    after_amount: int | None = None

    before_amount: int | None = None
    """In minor units; absent when the date is past what can be projected."""

    first_step_amount: int | None = None
    """A ramp's first step, in minor units."""

    ramp_from: date | None = None
    """A ramp's first step, half of each price change, before `effective_date`."""
