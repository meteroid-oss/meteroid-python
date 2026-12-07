# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .coupon_applies_to_patch import CouponAppliesToPatch, CouponAppliesToPatchParam
    from .coupon_discount import CouponDiscount, CouponDiscountParam
    from .coupon_eligibility import CouponEligibility, CouponEligibilityParam
    from .duration_input import DurationInput, DurationInputParam


@dataclasses.dataclass(kw_only=True)
class UpdateCoupon(BaseModel):
    """A merge patch: a field left out is unchanged, `null` clears it. The code, the redemption
    limit and `reusable` never change. A coupon with a discount takes `discount` (replaced whole,
    never switching between promotional credit and an invoice discount) and `duration`; a coupon
    giving an offer takes `offer`."""

    applies_to: CouponAppliesToPatch | CouponAppliesToPatchParam | None | Unset = UNSET

    description: str | None | Unset = UNSET

    discount: CouponDiscount | CouponDiscountParam | None | Unset = UNSET

    duration: DurationInput | DurationInputParam | None | Unset = UNSET
    """`forever` or `months`; past redemptions keep theirs."""

    eligibility: CouponEligibility | CouponEligibilityParam | None | Unset = UNSET

    expires_at: datetime | None | Unset = UNSET

    offer: str | None | Unset = UNSET
    """The catalog offer it gives from its next redemption, by code or id; past redemptions keep
    what they were given."""

    valid_from: datetime | None | Unset = UNSET


class UpdateCouponParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateCoupon` as a dict, keyed by its JSON names: methods take either."""

    applies_to: CouponAppliesToPatch | CouponAppliesToPatchParam | None

    description: str | None

    discount: CouponDiscount | CouponDiscountParam | None

    duration: DurationInput | DurationInputParam | None
    """`forever` or `months`; past redemptions keep theirs."""

    eligibility: CouponEligibility | CouponEligibilityParam | None

    expires_at: datetime | None

    offer: str | None
    """The catalog offer it gives from its next redemption, by code or id; past redemptions keep
    what they were given."""

    valid_from: datetime | None
