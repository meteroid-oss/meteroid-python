# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_ref import AddOnRef
    from .applied_coupon_id import AppliedCouponId
    from .discount_value import DiscountValue
    from .grant_dates import GrantDates
    from .offer_grant_id import OfferGrantId
    from .offer_grant_source import OfferGrantSource
    from .offer_grant_window import OfferGrantWindow
    from .subscription_grant_status import SubscriptionGrantStatus


@dataclasses.dataclass(kw_only=True)
class SubscriptionDiscountGrant(BaseModel):
    """A discount grant on the subscription, billed through its coupon redemption."""

    add_ons: list[AddOnRef]
    """Only these add-ons' lines; the whole invoice when empty."""

    applied_at: datetime

    applied_coupon: AppliedCouponId
    """The coupon redemption it bills through."""

    dates: GrantDates

    discount: DiscountValue

    id: OfferGrantId
    """The offer's grant."""

    source: OfferGrantSource

    status: SubscriptionGrantStatus

    type: t.Literal["discount"] = "discount"
    """`discount`: names this variant of `SubscriptionGrant`."""

    window: OfferGrantWindow
