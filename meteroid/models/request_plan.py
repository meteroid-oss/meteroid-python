# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class RequestPlan(BaseModel):
    """The `RequestPlan` object."""

    plan: str
    """The plan, by code or id."""

    type: t.Literal["plan"] = "plan"
    """`plan`: names this variant of `CreateFeatureRequestItem`."""

    trial_days: int | None | Unset = UNSET
    """Asks for a trial of so many days (1 to 365)."""


class _RequestPlanParamRequired(t.TypedDict):
    plan: str
    """The plan, by code or id."""

    type: t.Literal["plan"]
    """`plan`: names this variant of `CreateFeatureRequestItem`."""


class RequestPlanParam(_RequestPlanParamRequired, total=False):
    """The JSON of :class:`RequestPlan` as a dict, keyed by its JSON names: methods take either."""

    trial_days: int | None
    """Asks for a trial of so many days (1 to 365)."""
