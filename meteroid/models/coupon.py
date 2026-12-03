# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_discount import CouponDiscount
    from .coupon_id import CouponId
    from .plan_id import PlanId


@dataclasses.dataclass(kw_only=True)
class Coupon(BaseModel):
    """The `Coupon` object."""

    code: str
    """A promotional-credit (`CREDIT`) code is stored upper-case; other codes as written. A code
    is redeemed by the coupon with exactly that code, else by the only live coupon equal to it
    ignoring the case of ASCII letters; several such coupons and no exact match make it
    ambiguous."""

    created_at: datetime

    disabled: bool

    discount: CouponDiscount

    id: CouponId

    plan_ids: list[PlanId]

    redemption_count: int

    reusable: bool

    archived_at: datetime | None = None

    description: str | None = None

    duration_months: int | None = None
    """Applies to billing periods starting within this many months of the first paid period: one
    whose service period (not invoice date) starts before that start plus these months. A free
    trial counts none; redemptions keep theirs. Neither this nor `recurring_value`: forever."""

    expires_at: datetime | None = None

    recurring_value: int | None = None
    """Invoices it discounts on a subscription, for coupons made before `duration_months`."""

    redemption_limit: int | None = None
