# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RolloutTotal(BaseModel):
    """The monthly recurring amounts of the subscriptions that move, in one currency."""

    after_monthly_amount: int

    before_monthly_amount: int
    """In minor units, coupons taken off and usage aside."""

    currency: str

    subscriptions: int
