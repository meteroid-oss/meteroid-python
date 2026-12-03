# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .plan_usage_pricing_model import (
        PlanUsagePricingModel,
        PlanUsagePricingModelParam,
    )


@dataclasses.dataclass(kw_only=True)
class OneTimePlanFee(BaseModel):
    """One-time fee"""

    quantity: int

    type: t.Literal["ONE_TIME"] = "ONE_TIME"

    unit_price: Decimal
    """The price of each unit, or of the first tier or package when `model` prices the quantity."""

    model: PlanUsagePricingModel | None = None
    """Per unit, tiered, volume or package pricing of `quantity`; `unit_price` × `quantity` when
    absent. When set, `unit_price` is ignored on input."""


class _OneTimePlanFeeParamRequired(t.TypedDict):
    quantity: int

    type: t.Literal["ONE_TIME"]

    unit_price: Decimal
    """The price of each unit, or of the first tier or package when `model` prices the quantity."""


class OneTimePlanFeeParam(_OneTimePlanFeeParamRequired, total=False):
    """The JSON of :class:`OneTimePlanFee` as a dict, keyed by its JSON names: methods take either."""

    model: PlanUsagePricingModel | PlanUsagePricingModelParam | None
    """Per unit, tiered, volume or package pricing of `quantity`; `unit_price` × `quantity` when
    absent. When set, `unit_price` is ignored on input."""
