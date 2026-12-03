# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .plan_id import PlanId


@dataclasses.dataclass(kw_only=True)
class TrialConfig(BaseModel):
    """The plan's trial, the same on every version: a create or replace sets it at once (a replace
    sent without one removes it), a read shows the plan's trial whatever version it reads."""

    duration_days: int

    is_free: bool
    """Nothing is billed during it: `true` for every trial written now. A trial recorded billed
    before reads `false`, accepted back unchanged on a replace; any other `false` is refused
    (`422`)."""

    trialing_plan_id: PlanId | None = None


class _TrialConfigParamRequired(t.TypedDict):
    duration_days: int

    is_free: bool
    """Nothing is billed during it: `true` for every trial written now. A trial recorded billed
    before reads `false`, accepted back unchanged on a replace; any other `false` is refused
    (`422`)."""


class TrialConfigParam(_TrialConfigParamRequired, total=False):
    """The JSON of :class:`TrialConfig` as a dict, keyed by its JSON names: methods take either."""

    trialing_plan_id: PlanId | None
