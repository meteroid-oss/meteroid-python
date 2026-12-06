# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_value import EntitlementValue
    from .level_resource import LevelResource
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class DecidingCandidate(BaseModel):
    """A subscription including the feature at the level, with the value its rows give there."""

    subscription: SubscriptionRef

    resource: LevelResource | None = None
    """The resource it is for; absent for a subscription of the customer as a whole."""

    value: EntitlementValue | None = None
