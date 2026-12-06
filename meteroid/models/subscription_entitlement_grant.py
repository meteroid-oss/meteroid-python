# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_effect import EntitlementEffect
    from .entitlement_id import EntitlementId
    from .entitlement_value import EntitlementValue
    from .feature_ref import FeatureRef
    from .grant_dates import GrantDates
    from .offer_grant_id import OfferGrantId
    from .offer_grant_source import OfferGrantSource
    from .offer_grant_window import OfferGrantWindow
    from .subscription_grant_status import SubscriptionGrantStatus


@dataclasses.dataclass(kw_only=True)
class SubscriptionEntitlementGrant(BaseModel):
    """An entitlement grant on the subscription."""

    applied_at: datetime

    dates: GrantDates

    effect: EntitlementEffect
    """How the value combines with the plan's: a subscription's row replaces it (`set`)."""

    entitlement: EntitlementId | None
    """The entitlement row; null until the subscription starts."""

    feature: FeatureRef

    id: OfferGrantId
    """The offer's grant."""

    source: OfferGrantSource

    status: SubscriptionGrantStatus

    type: t.Literal["entitlement"] = "entitlement"
    """`entitlement`: names this variant of `SubscriptionGrant`."""

    value: EntitlementValue

    window: OfferGrantWindow
