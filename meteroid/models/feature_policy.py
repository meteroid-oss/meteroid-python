# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .policy_at_limit import PolicyAtLimit, PolicyAtLimitLiteral
    from .policy_period import PolicyPeriod, PolicyPeriodParam
    from .policy_resets import PolicyResets, PolicyResetsLiteral


@dataclasses.dataclass(kw_only=True)
class FeaturePolicy(BaseModel):
    """A limit's policy. A limit counted by your app never resets and is `DENY_NEW`."""

    at_limit: PolicyAtLimit

    resets: PolicyResets

    grace_pct: int | None = None

    period: PolicyPeriod | None = None
    """`CALENDAR`, `FIXED` and `SLIDING` only."""

    thresholds: list[int] | None = None
    """Percents of the limit at which an alert is sent, ascending."""


class _FeaturePolicyParamRequired(t.TypedDict):
    at_limit: PolicyAtLimit | PolicyAtLimitLiteral

    resets: PolicyResets | PolicyResetsLiteral


class FeaturePolicyParam(_FeaturePolicyParamRequired, total=False):
    """The JSON of :class:`FeaturePolicy` as a dict, keyed by its JSON names: methods take either."""

    grace_pct: int

    period: PolicyPeriod | PolicyPeriodParam | None
    """`CALENDAR`, `FIXED` and `SLIDING` only."""

    thresholds: list[int]
    """Percents of the limit at which an alert is sent, ascending."""
