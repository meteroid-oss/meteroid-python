# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class MinimumOfThePlan(BaseModel):
    """The plan's minimum."""

    type: t.Literal["plan"] = "plan"
    """`plan`: names this variant of `SubscriptionMinimumInput`."""


class MinimumOfThePlanParam(t.TypedDict):
    """The JSON of :class:`MinimumOfThePlan` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["plan"]
    """`plan`: names this variant of `SubscriptionMinimumInput`."""
