# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_effect import EntitlementEffect
    from .entitlement_value import EntitlementValue
    from .feature_ref import FeatureRef
    from .offer_grant_id import OfferGrantId
    from .offer_grant_window import OfferGrantWindow


@dataclasses.dataclass(kw_only=True)
class OfferEntitlementGrant(BaseModel):
    """A feature's value given for the window."""

    effect: EntitlementEffect
    """How the value combines with the plan's: a subscription's row replaces it (`set`)."""

    feature: FeatureRef

    id: OfferGrantId

    type: t.Literal["entitlement"] = "entitlement"
    """`entitlement`: names this variant of `OfferGrant`."""

    value: EntitlementValue

    window: OfferGrantWindow
