# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_ref import CouponRef
    from .customer_ref import CustomerRef
    from .offer_grant_source_type import OfferGrantSourceType
    from .offer_ref import OfferRef
    from .subscription import Subscription
    from .subscription_grant import SubscriptionGrant


@dataclasses.dataclass(kw_only=True)
class OfferAppliedEventData(BaseModel):
    """An offer was applied to a subscription: its plan's start offer or a catalog offer at its
    creation, one a coupon's code, the cancel flow or a signed quote gives, or one applied to the
    running subscription. Sent once per application."""

    applied_at: datetime

    customer: CustomerRef

    grants: list[SubscriptionGrant]
    """The grants it gives, as the subscription's `grants` read them."""

    offer: OfferRef
    """The offer applied."""

    source: OfferGrantSourceType
    """How it came to the subscription."""

    subscription: Subscription
    """The subscription, as `GET /subscriptions/{id}` reads it."""

    coupon: CouponRef | None = None
    """The coupon whose code gave it."""
