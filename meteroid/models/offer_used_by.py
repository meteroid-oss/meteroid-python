# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_ref import CouponRef
    from .plan_ref import PlanRef


@dataclasses.dataclass(kw_only=True)
class OfferUsedBy(BaseModel):
    """What gives the offer: the plans naming it as their start offer, the coupons whose code gives
    it; and how many subscriptions were given it."""

    coupons: list[CouponRef]

    plans: list[PlanRef]

    subscriptions: int
    """Subscriptions given it, those that never started aside."""
