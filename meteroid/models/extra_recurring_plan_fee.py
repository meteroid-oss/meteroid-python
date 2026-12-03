# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billing_period_enum import BillingPeriodEnum, BillingPeriodEnumLiteral
    from .billing_type import BillingType, BillingTypeLiteral
    from .plan_usage_pricing_model import (
        PlanUsagePricingModel,
        PlanUsagePricingModelParam,
    )


@dataclasses.dataclass(kw_only=True)
class ExtraRecurringPlanFee(BaseModel):
    """Extra recurring fee"""

    billing_type: BillingType

    cadence: BillingPeriodEnum

    quantity: int

    type: t.Literal["EXTRA_RECURRING"] = "EXTRA_RECURRING"

    unit_price: Decimal
    """The price of each unit, or of the first tier or package when `model` prices the quantity."""

    model: PlanUsagePricingModel | None = None
    """Per unit, tiered, volume or package pricing of `quantity`; `unit_price` × `quantity` when
    absent. When set, `unit_price` is ignored on input."""


class _ExtraRecurringPlanFeeParamRequired(t.TypedDict):
    billing_type: BillingType | BillingTypeLiteral

    cadence: BillingPeriodEnum | BillingPeriodEnumLiteral

    quantity: int

    type: t.Literal["EXTRA_RECURRING"]

    unit_price: Decimal
    """The price of each unit, or of the first tier or package when `model` prices the quantity."""


class ExtraRecurringPlanFeeParam(_ExtraRecurringPlanFeeParamRequired, total=False):
    """The JSON of :class:`ExtraRecurringPlanFee` as a dict, keyed by its JSON names: methods take either."""

    model: PlanUsagePricingModel | PlanUsagePricingModelParam | None
    """Per unit, tiered, volume or package pricing of `quantity`; `unit_price` × `quantity` when
    absent. When set, `unit_price` is ignored on input."""
