# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .recurring_amount import RecurringAmount


@dataclasses.dataclass(kw_only=True)
class AfterTrial(BaseModel):
    """What the subscription bills once its trial ends: its recurring fees per cadence, before
    coupons, usage and tax."""

    currency: str
    """ISO 4217."""

    recurring: list[RecurringAmount]
    """One per cadence, the subscription's own first; empty when only usage is billed."""

    start_date: date
    """The trial's end, when billing starts."""
