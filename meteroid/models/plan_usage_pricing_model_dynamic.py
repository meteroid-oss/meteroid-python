# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PlanUsagePricingModelDynamic(BaseModel):
    """The amount the metric sums, in major units of the price currency (12.34, not 1234), billed
    as is: each event carries its own price."""

    type: t.Literal["DYNAMIC"] = "DYNAMIC"


class PlanUsagePricingModelDynamicParam(t.TypedDict):
    """The JSON of :class:`PlanUsagePricingModelDynamic` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["DYNAMIC"]
