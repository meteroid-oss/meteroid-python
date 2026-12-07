# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .offer_grant_end_reason import OfferGrantEndReason
    from .offer_ref import OfferRef
    from .subscription import Subscription
    from .subscription_grant import SubscriptionGrant


@dataclasses.dataclass(kw_only=True)
class OfferGrantEndedEventData(BaseModel):
    """A grant of an offer applied to a subscription ended: its window over, its subscription
    ended or never started, or ended early on request."""

    customer: CustomerRef

    ended_at: datetime
    """When it ended."""

    grant: SubscriptionGrant
    """The grant, as the subscription's `grants` read it."""

    offer: OfferRef
    """The offer that gave it."""

    reason: OfferGrantEndReason

    subscription: Subscription
    """The subscription, as `GET /subscriptions/{id}` reads it."""
