# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .check_hint import CheckHint
    from .check_level import CheckLevel
    from .check_reason import CheckReason
    from .check_reason_type import CheckReasonType
    from .entitlement_value import EntitlementValue
    from .feature_ref import FeatureRef
    from .spend_limit_reached import SpendLimitReached
    from .usage_source import UsageSource


@dataclasses.dataclass(kw_only=True)
class EntitlementCheck(BaseModel):
    """Whether the customer may use `requested` more of a feature now: every level must allow."""

    allowed: bool

    as_of: datetime
    """When the usage the answer uses was counted: now, or, while usage cannot be read, the
    last live count (`usage_source: live`)."""

    attributes_ignored: list[str]
    """Attributes the request asserted that the stored resource holds other values of: the
    stored ones were used."""

    feature: FeatureRef

    in_overage: bool
    """The request goes past a limit that allows usage past it and bills it: allowed, and billed."""

    levels: list[CheckLevel]
    """The primary level first."""

    near_limit: bool
    """A level is within 5% of a limit that refuses, or past it: check before every use, and do
    not cache an answer that allows."""

    usage_source: UsageSource

    warnings: list[str]
    """`usage_unavailable`: a level's usage could not be read, its `used` is absent."""

    hint: CheckHint | None = None

    limit: Decimal | None = None

    reason: CheckReason | None = None
    """Absent when allowed."""

    reason_type: CheckReasonType | None = None

    remaining: Decimal | None = None
    """Left before the limit, not counting its grace; on a limit counted from credits, the
    balance `requested` (in credits) is weighed against."""

    retry_at: datetime | None = None
    """When a refusal may lift: the latest reset among the refusing levels when each is a limit
    that resets, or 30 seconds ahead when usage could not be read."""

    spend_limits_reached: list[SpendLimitReached] | None = None
    """The customer's spend limits whose usage charges reached their amount. They never make
    the check refuse: stopping usage at a limit whose `action` is `stop` is up to you."""

    used: Decimal | None = None
    """`used`, `limit` and `remaining` are the refusing level's, else the primary level's; absent
    without a limit."""

    value: EntitlementValue | None = None
    """The primary level's value, capped by the other levels."""
