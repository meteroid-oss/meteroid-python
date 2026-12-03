# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PerUnitPlanPricing(BaseModel):
    """The `PerUnitPlanPricing` object."""

    rate: Decimal

    type: t.Literal["PER_UNIT"] = "PER_UNIT"


class PerUnitPlanPricingParam(t.TypedDict):
    """The JSON of :class:`PerUnitPlanPricing` as a dict, keyed by its JSON names: methods take either."""

    rate: Decimal

    type: t.Literal["PER_UNIT"]
