# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_id import CustomerId
    from .offer_grant_end_reason import OfferGrantEndReason
    from .offer_grant_id import OfferGrantId
    from .offer_grant_type import OfferGrantType
    from .offer_id import OfferId
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class OfferGrantEndedEventData(BaseModel):
    """A grant of an offer applied to a subscription ended: its window over, or before it."""

    customer_id: CustomerId

    ended_at: datetime

    grant_id: OfferGrantId

    offer_id: OfferId

    reason: OfferGrantEndReason

    subscription_id: SubscriptionId

    kind: OfferGrantType | None = None
    """What it gave; absent for a kind this version does not know."""
