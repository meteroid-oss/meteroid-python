# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .plan_ref import PlanRef


@dataclasses.dataclass(kw_only=True)
class SwitchWithoutPaymentMethod(BaseModel):
    """It moves to `plan`."""

    plan: PlanRef
    """The plan switched to, at its version."""

    type: t.Literal["switch"] = "switch"
    """`switch`: names this variant of `TrialMissingPaymentMethod`."""
