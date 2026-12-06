# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .applied_coupon_id import AppliedCouponId
    from .applied_coupon_status import AppliedCouponStatus
    from .coupon_ref import CouponRef
    from .duration import Duration
    from .offer_ref import OfferRef


@dataclasses.dataclass(kw_only=True)
class AppliedCoupon(BaseModel):
    """A code redeemed on the subscription. A code with its own discount carries the discount as it
    was redeemed (`id`, `duration`, its dates and `applied_count`); a code giving a catalog offer
    names the offer, its grants carrying what it gives (`grants`)."""

    coupon: CouponRef
    """The coupon whose code was redeemed."""

    redeemed_at: datetime
    """When the code was redeemed."""

    status: AppliedCouponStatus
    """Where the redemption stands."""

    applied_count: int | None = None
    """Invoices it discounted; absent before the first."""

    duration: Duration | None = None
    """How long it discounts, as redeemed (an edit of the coupon reaches later redemptions
    only); absent for credit and for a code giving an offer."""

    end_date: date | None = None
    """Exclusive: the day it stops discounting, for one lasting months."""

    id: AppliedCouponId | None = None
    """The redemption of a code with its own discount, as a grant's `applied_coupon` names
    one; absent for a code giving a catalog offer."""

    offer: OfferRef | None = None
    """The catalog offer the code gives; absent for a code with its own discount."""

    start_date: date | None = None
    """The first day of the first period it discounts."""
