# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_end import AddOnEnd
    from .add_on_ref import AddOnRef
    from .grant_dates import GrantDates
    from .offer_grant_id import OfferGrantId
    from .offer_grant_source import OfferGrantSource
    from .offer_grant_window import OfferGrantWindow
    from .subscription_add_on_id import SubscriptionAddOnId
    from .subscription_grant_status import SubscriptionGrantStatus


@dataclasses.dataclass(kw_only=True)
class SubscriptionAddOnGrant(BaseModel):
    """An add-on grant on the subscription."""

    add_on: AddOnRef

    applied_at: datetime

    at_end: AddOnEnd

    dates: GrantDates

    id: OfferGrantId
    """The offer's grant."""

    quantity: int

    source: OfferGrantSource

    status: SubscriptionGrantStatus

    subscription_add_on: SubscriptionAddOnId | None
    """The add-on given; null once withdrawn before it started."""

    type: t.Literal["add_on"] = "add_on"
    """`add_on`: names this variant of `SubscriptionGrant`."""

    window: OfferGrantWindow
