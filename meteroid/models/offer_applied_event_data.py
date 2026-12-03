# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_id import CouponId
    from .customer_id import CustomerId
    from .offer_application_source import OfferApplicationSource
    from .offer_grant_id import OfferGrantId
    from .offer_id import OfferId
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class OfferAppliedEventData(BaseModel):
    """An offer was applied to a subscription: at its creation, from a coupon, or later."""

    applied_at: datetime

    customer_id: CustomerId

    grant_ids: list[OfferGrantId]
    """The grants it gives."""

    offer_id: OfferId

    subscription_id: SubscriptionId

    coupon_id: CouponId | None = None
    """The coupon whose code gave it."""

    source: OfferApplicationSource | None = None
    """Absent for a source this version does not know."""
