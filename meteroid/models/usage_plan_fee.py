# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billable_metric_id import BillableMetricId
    from .billing_period_enum import BillingPeriodEnum, BillingPeriodEnumLiteral
    from .plan_fee_credit_unit import PlanFeeCreditUnit, PlanFeeCreditUnitParam
    from .plan_usage_pricing_model import (
        PlanUsagePricingModel,
        PlanUsagePricingModelParam,
    )


@dataclasses.dataclass(kw_only=True)
class UsagePlanFee(BaseModel):
    """Usage-based fee"""

    cadence: BillingPeriodEnum

    metric_id: BillableMetricId

    pricing: PlanUsagePricingModel

    type: t.Literal["USAGE"] = "USAGE"

    credit_unit: PlanFeeCreditUnit | None = None
    """Prices the usage in a credit unit: `pricing` amounts are then numbers of credits, drawn
    from the customer's balance in that unit before anything is billed in money. Absent prices
    the usage in the plan currency. A replacement (`PUT`) must send it again to keep it."""


class _UsagePlanFeeParamRequired(t.TypedDict):
    cadence: BillingPeriodEnum | BillingPeriodEnumLiteral

    metric_id: BillableMetricId

    pricing: PlanUsagePricingModel | PlanUsagePricingModelParam

    type: t.Literal["USAGE"]


class UsagePlanFeeParam(_UsagePlanFeeParamRequired, total=False):
    """The JSON of :class:`UsagePlanFee` as a dict, keyed by its JSON names: methods take either."""

    credit_unit: PlanFeeCreditUnit | PlanFeeCreditUnitParam | None
    """Prices the usage in a credit unit: `pricing` amounts are then numbers of credits, drawn
    from the customer's balance in that unit before anything is billed in money. Absent prices
    the usage in the plan currency. A replacement (`PUT`) must send it again to keep it."""
