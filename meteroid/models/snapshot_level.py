# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_check_reason import EntitlementCheckReason
    from .entitlement_contribution import EntitlementContribution
    from .entitlement_value import EntitlementValue
    from .feature_policy import FeaturePolicy


@dataclasses.dataclass(kw_only=True)
class SnapshotLevel(BaseModel):
    """A feature at one level, as the snapshot reads it."""

    path: str
    """`""` for the customer, else `<type code>=<key value>`."""

    policy: FeaturePolicy

    deciding_subscription_id: str | None = None

    level: str | None = None
    """The level's resource type code, e.g. `site`; absent for the customer level."""

    origin: EntitlementContribution | None = None
    """The row that set the value, with its source's name; absent without a value."""

    reason: EntitlementCheckReason | None = None
    """`RESOURCE_REQUIRED` or `NOT_SUBSCRIBED` when the level needs another resource."""

    remaining: Decimal | None = None
    """A limit counted from a credit balance: the balance, never below 0."""

    reset_at: datetime | None = None

    used: Decimal | None = None

    value: EntitlementValue | None = None
    """Absent without a value: see `reason`; else nothing is imposed, or on the feature's own
    level, it is not entitled."""
