# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .entitlement_overage_behavior import (
        EntitlementOverageBehavior,
        EntitlementOverageBehaviorLiteral,
    )
    from .reset_period import ResetPeriod, ResetPeriodParam


@dataclasses.dataclass(kw_only=True)
class MeteredEntitlementValue(BaseModel):
    """A limit: no `limit` is unlimited, `enabled: false` is off. Resets, behavior at the limit and
    thresholds are the feature's `policy` or a Set to row's `policy_override`. The deprecated terms
    are read on writes: a Set to row takes them as its override, others refuse them unless equal."""

    type: t.Literal["METERED"] = "METERED"

    enabled: bool | None = None

    grace_pct: int | None = None
    """Deprecated: the policy's `grace_pct`.

    .. deprecated:: This field is deprecated."""

    group_by: str | None = None
    """Deprecated: no longer supported, a limit applies per resource instead (`level`). Only
    `null` is accepted.

    .. deprecated:: This field is deprecated."""

    limit: Decimal | None = None

    overage_behavior: EntitlementOverageBehavior | None = None
    """Deprecated: the policy's `at_limit` (`ALLOW` is `ALLOW_AND_BILL`, `BLOCK` is `DENY`)."""

    reset_period: ResetPeriod | None = None
    """Deprecated: the policy's `resets` and `period`. Write-only, like the terms below: one
    omitted keeps the policy in effect; `null` sets the others to their default."""

    thresholds: list[int] | None = None
    """Deprecated: the policy's `thresholds`.

    .. deprecated:: This field is deprecated."""

    warning_threshold_pct: int | None = None
    """Deprecated: a single threshold, read only when `thresholds` is omitted or empty.

    .. deprecated:: This field is deprecated."""


class _MeteredEntitlementValueParamRequired(t.TypedDict):
    type: t.Literal["METERED"]


class MeteredEntitlementValueParam(_MeteredEntitlementValueParamRequired, total=False):
    """The JSON of :class:`MeteredEntitlementValue` as a dict, keyed by its JSON names: methods take either."""

    enabled: bool

    grace_pct: int | None
    """Deprecated: the policy's `grace_pct`."""

    group_by: str | None
    """Deprecated: no longer supported, a limit applies per resource instead (`level`). Only
    `null` is accepted."""

    limit: Decimal | None

    overage_behavior: (
        EntitlementOverageBehavior | EntitlementOverageBehaviorLiteral | None
    )
    """Deprecated: the policy's `at_limit` (`ALLOW` is `ALLOW_AND_BILL`, `BLOCK` is `DENY`)."""

    reset_period: ResetPeriod | ResetPeriodParam | None
    """Deprecated: the policy's `resets` and `period`. Write-only, like the terms below: one
    omitted keeps the policy in effect; `null` sets the others to their default."""

    thresholds: list[int] | None
    """Deprecated: the policy's `thresholds`."""

    warning_threshold_pct: int | None
    """Deprecated: a single threshold, read only when `thresholds` is omitted or empty."""
