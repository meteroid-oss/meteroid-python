# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .plan_ref import PlanRef


@dataclasses.dataclass(kw_only=True)
class RequestedPlan(BaseModel):
    """A plan asked for, or a trial of it."""

    id: str

    plan: PlanRef

    type: t.Literal["plan"] = "plan"
    """`plan`: names this variant of `FeatureRequestItem`."""

    trial_days: int | None = None
