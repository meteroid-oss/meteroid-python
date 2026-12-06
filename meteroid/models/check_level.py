# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .check_reason import CheckReason
    from .entitlement_value import EntitlementValue
    from .level_explain import LevelExplain
    from .level_kind import LevelKind
    from .level_resource import LevelResource
    from .resource_type_ref import ResourceTypeRef
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class CheckLevel(BaseModel):
    """A level, as checked: the customer as a whole, or the resource the check names."""

    allowed: bool

    in_overage: bool
    """Past the limit of a level that allows usage past it and bills it."""

    level: LevelKind

    near_limit: bool

    primary: bool
    """The level the feature applies per (`applies_per`, else the customer): its value is the
    feature's. The other levels can only cap it."""

    deciding_subscription: SubscriptionRef | None = None
    """The subscription whose value applies here, when several include the feature."""

    explain: LevelExplain | None = None

    limit: Decimal | None = None

    reason: CheckReason | None = None

    remaining: Decimal | None = None
    """A limit counted from credits: the credit in its unit the deciding subscription can spend
    (its own and credit of no subscription, restricted to no product or to the feature's),
    never below 0."""

    reset_at: datetime | None = None

    resource: LevelResource | None = None
    """With `level: resource_type`: the resource this level is for."""

    resource_type: ResourceTypeRef | None = None
    """With `level: resource_type`."""

    used: Decimal | None = None

    value: EntitlementValue | None = None
