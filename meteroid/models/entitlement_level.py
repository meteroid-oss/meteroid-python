# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .check_reason import CheckReason
    from .entitlement_value import EntitlementValue
    from .level_kind import LevelKind
    from .level_resource import LevelResource
    from .origin import Origin
    from .policy import Policy
    from .resource_type_ref import ResourceTypeRef
    from .subscription_ref import SubscriptionRef
    from .usage_window import UsageWindow


@dataclasses.dataclass(kw_only=True)
class EntitlementLevel(BaseModel):
    """A feature at one level: the customer as a whole, or the resource the request names."""

    level: LevelKind

    primary: bool
    """The level the feature applies per (`applies_per`, else the customer): its value is the
    feature's, and none there means not entitled. The other levels can only cap it."""

    deciding_subscription: SubscriptionRef | None = None
    """The subscription whose value applies here, when several include the feature."""

    origin: Origin | None = None

    policy: Policy | None = None
    """A limit's policy: the feature's, or the one a `set` row gives in its place."""

    reason: CheckReason | None = None
    """`resource_required` or `not_subscribed`."""

    remaining: Decimal | None = None
    """A limit counted from credits that is `on`: the credit in its unit the deciding
    subscription can spend, never below 0."""

    resource: LevelResource | None = None
    """With `level: resource_type`: the resource this level is for."""

    resource_type: ResourceTypeRef | None = None
    """With `level: resource_type`."""

    used: Decimal | None = None
    """A limit's usage: the count your app reported, or the metric's events for this level over
    `window`. Absent when it could not be read (warning `usage_unavailable`)."""

    value: EntitlementValue | None = None
    """Absent on the primary level: not entitled (`reason` tells when a resource is needed).
    Absent on another level: nothing caps the value there."""

    window: UsageWindow | None = None
