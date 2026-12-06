# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .coupon_applies_to import CouponAppliesTo, CouponAppliesToParam
    from .coupon_discount import CouponDiscount, CouponDiscountParam
    from .coupon_eligibility import CouponEligibility, CouponEligibilityParam
    from .duration_input import DurationInput, DurationInputParam


@dataclasses.dataclass(kw_only=True)
class CreateCoupon(BaseModel):
    """A coupon to create: exactly one of `discount` and `offer`. Its code, what it gives, its
    redemption limit and `reusable` never change after, but the offer a coupon gives."""

    code: str
    """1 to 64 ASCII letters, digits, `-` or `_`, unique among live coupons ignoring case."""

    applies_to: CouponAppliesTo | CouponAppliesToParam | None = None
    """The plans and add-ons it may be redeemed with; anything when left out. A coupon giving
    an offer is scoped to plans only."""

    description: str | None | Unset = UNSET

    discount: CouponDiscount | CouponDiscountParam | None | Unset = UNSET
    """Its own discount or promotional credit."""

    duration: DurationInput | DurationInputParam | None | Unset = UNSET
    """With a discount: `forever` when left out, else `months`. Promotional credit and a coupon
    giving an offer take none."""

    eligibility: CouponEligibility | CouponEligibilityParam | None | Unset = UNSET
    """Who may redeem it; anyone with the code when left out."""

    expires_at: datetime | None | Unset = UNSET
    """Not redeemable from then on."""

    offer: str | None | Unset = UNSET
    """The catalog offer it gives, by code or id: live, not archived."""

    redemption_limit: int | None | Unset = UNSET
    """How many subscriptions may redeem it, 1 at least; no limit when left out."""

    reusable: bool | None = None
    """Never on promotional credit, nor on a coupon giving an offer that gives credit."""

    valid_from: datetime | None | Unset = UNSET
    """Not redeemable before; before `expires_at` when both are sent."""


class _CreateCouponParamRequired(t.TypedDict):
    code: str
    """1 to 64 ASCII letters, digits, `-` or `_`, unique among live coupons ignoring case."""


class CreateCouponParam(_CreateCouponParamRequired, total=False):
    """The JSON of :class:`CreateCoupon` as a dict, keyed by its JSON names: methods take either."""

    applies_to: CouponAppliesTo | CouponAppliesToParam
    """The plans and add-ons it may be redeemed with; anything when left out. A coupon giving
    an offer is scoped to plans only."""

    description: str | None

    discount: CouponDiscount | CouponDiscountParam | None
    """Its own discount or promotional credit."""

    duration: DurationInput | DurationInputParam | None
    """With a discount: `forever` when left out, else `months`. Promotional credit and a coupon
    giving an offer take none."""

    eligibility: CouponEligibility | CouponEligibilityParam | None
    """Who may redeem it; anyone with the code when left out."""

    expires_at: datetime | None
    """Not redeemable from then on."""

    offer: str | None
    """The catalog offer it gives, by code or id: live, not archived."""

    redemption_limit: int | None
    """How many subscriptions may redeem it, 1 at least; no limit when left out."""

    reusable: bool
    """Never on promotional credit, nor on a coupon giving an offer that gives credit."""

    valid_from: datetime | None
    """Not redeemable before; before `expires_at` when both are sent."""
