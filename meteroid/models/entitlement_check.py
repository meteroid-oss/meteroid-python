# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .config_value import ConfigValue
    from .entitlement_check_feature import EntitlementCheckFeature
    from .entitlement_check_limit import EntitlementCheckLimit
    from .entitlement_check_period import EntitlementCheckPeriod
    from .entitlement_check_reason import EntitlementCheckReason
    from .entitlement_check_reason_type import EntitlementCheckReasonType
    from .entitlement_level_state import EntitlementLevelState
    from .usage_source import UsageSource


@dataclasses.dataclass(kw_only=True)
class EntitlementCheck(BaseModel):
    """Whether a customer may consume more of a feature now. Every level on the path must allow."""

    allowed: bool

    as_of: datetime
    """When the answer was given; while usage cannot be read, when the usage that answered was last
    counted."""

    attributes_ignored: list[str]

    exact: bool
    """True when the usage was read when checking."""

    feature: EntitlementCheckFeature

    has_access: bool
    """Same as `allowed`."""

    in_overage: bool
    """A limit that allows overage is exceeded by the request: access is granted, and billed."""

    lag_ms: int
    """Deprecated: always 0."""

    levels: list[EntitlementLevelState]

    limits: list[EntitlementCheckLimit]
    """Deprecated: always empty. Customer-specific limits are entitlement overrides, reported in
    `used`, `limit` and `remaining`."""

    near_limit: bool
    """True when a level is within 5% of its hard limit or past it (used against the limit). While
    true, check before every request and do not cache an answer that grants access."""

    reason: EntitlementCheckReason

    usage_source: UsageSource

    warnings: list[str]

    hint: str | None = None
    """`resource_omitted`: customer subscriptions answered while resource ones include the feature."""

    limit: Decimal | None = None

    period: EntitlementCheckPeriod | None = None
    """The current period of the limit's usage; absent for a limit counted by your app."""

    reason_type: EntitlementCheckReasonType | None = None

    remaining: Decimal | None = None
    """Units left before the limit, grace excluded; for a limit counted from a credit balance, the
    balance (`requested` is in credits)."""

    retry_after_ms: int | None = None
    """When to check again, in milliseconds."""

    used: Decimal | None = None
    """`used`, `limit`, `remaining` and `period` report the level that denies, else the feature's
    own. Absent without a limit."""

    value: ConfigValue | None = None
    """The value of a `VALUE` feature."""
