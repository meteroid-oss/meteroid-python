# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_applies_to import CouponAppliesTo
    from .coupon_discount import CouponDiscount
    from .coupon_eligibility import CouponEligibility
    from .coupon_id import CouponId
    from .duration import Duration
    from .offer_ref import OfferRef


@dataclasses.dataclass(kw_only=True)
class Coupon(BaseModel):
    """A code customers redeem: it gives its own discount or promotional credit, or a catalog offer,
    fixed when it is created."""

    applies_to: CouponAppliesTo
    """The plans and add-ons it may be redeemed with."""

    archived: bool
    """Archived: no longer redeemable, its code free for a new coupon."""

    code: str
    """What customers redeem: exactly, else ignoring the case of ASCII letters when one live
    coupon matches so. A promotional credit code is stored upper-case."""

    created_at: datetime

    disabled: bool
    """Not redeemable until enabled again; its redemptions keep what they were given."""

    discount: CouponDiscount | None
    """What it takes off; null for a coupon giving an offer."""

    duration: Duration | None
    """How long it discounts a subscription it is redeemed on; null for promotional credit and a
    coupon giving an offer (its grants have their windows)."""

    id: CouponId

    offer: OfferRef | None
    """The catalog offer it gives; null for a coupon with a discount of its own."""

    redemption_count: int
    """How many times it was redeemed."""

    reusable: bool
    """One customer may redeem it more than once."""

    updated_at: datetime

    description: str | None = None

    eligibility: CouponEligibility | None = None
    """Absent: anyone with the code."""

    expires_at: datetime | None = None
    """Not redeemable from then on; its redemptions keep what they were given. Absent: it never
    expires."""

    last_redemption_at: datetime | None = None
    """Absent: never redeemed."""

    redemption_limit: int | None = None
    """How many subscriptions may redeem it; none: no limit."""

    valid_from: datetime | None = None
    """Not redeemable before; none: from its creation."""
