# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billable_metric_id import BillableMetricId
    from .billing_period_enum import BillingPeriodEnum, BillingPeriodEnumLiteral
    from .capacity_threshold import CapacityThreshold, CapacityThresholdParam
    from .plan_fee_credit_unit import PlanFeeCreditUnit, PlanFeeCreditUnitParam


@dataclasses.dataclass(kw_only=True)
class CapacityPlanFee(BaseModel):
    """Capacity-based fee with included committed usage and overage"""

    cadence: BillingPeriodEnum

    metric_id: BillableMetricId

    thresholds: list[CapacityThreshold]

    type: t.Literal["CAPACITY"] = "CAPACITY"

    credit_unit: PlanFeeCreditUnit | None = None
    """Prices the overage in a credit unit: `per_unit_overage` is then a number of credits, drawn
    from the customer's balance in that unit before anything is billed in money. Absent prices
    the overage in the plan currency. A replacement (`PUT`) must send it again to keep it."""


class _CapacityPlanFeeParamRequired(t.TypedDict):
    cadence: BillingPeriodEnum | BillingPeriodEnumLiteral

    metric_id: BillableMetricId

    thresholds: t.Sequence[CapacityThreshold | CapacityThresholdParam]

    type: t.Literal["CAPACITY"]


class CapacityPlanFeeParam(_CapacityPlanFeeParamRequired, total=False):
    """The JSON of :class:`CapacityPlanFee` as a dict, keyed by its JSON names: methods take either."""

    credit_unit: PlanFeeCreditUnit | PlanFeeCreditUnitParam | None
    """Prices the overage in a credit unit: `per_unit_overage` is then a number of credits, drawn
    from the customer's balance in that unit before anything is billed in money. Absent prices
    the overage in the plan currency. A replacement (`PUT`) must send it again to keep it."""
