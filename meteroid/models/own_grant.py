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
class OwnGrant(BaseModel):
    """What this subscription's own rows grant on a level another subscription decides."""

    deciding_subscription: SubscriptionRef

    deciding_plan_name: str | None = None
    """The name of the deciding subscription's plan."""

    deciding_resource: LevelResource | None = None
    """The resource the deciding subscription is for; absent for a subscription of the customer
    as a whole."""

    value: EntitlementValue | None = None
    """Absent when it includes the feature through its product alone."""
