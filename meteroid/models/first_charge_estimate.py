# this file is @generated
from __future__ import annotations

import dataclasses
import datetime as _datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class FirstChargeEstimate(BaseModel):
    """What the trial's end is estimated to charge first: the opening invoice billed from its end,
    with coupons and tax as they stand and before any usage. An estimate: usage, coupons and tax
    may change it."""

    amount: int
    """In minor units of `currency`."""

    currency: str
    """ISO 4217."""

    date: _datetime.date
    """The day it is charged: the trial's end."""
