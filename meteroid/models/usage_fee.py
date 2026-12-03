# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billable_metric_id import BillableMetricId
    from .fee_credit_unit import FeeCreditUnit
    from .usage_pricing_model import UsagePricingModel


@dataclasses.dataclass(kw_only=True)
class UsageFee(BaseModel):
    """The `UsageFee` object."""

    metric_id: BillableMetricId

    model: UsagePricingModel

    type: t.Literal["USAGE"] = "USAGE"

    credit_unit: FeeCreditUnit | None = None
    """Set when the usage is priced in a credit unit: the model's amounts are then numbers of
    credits, drawn from the customer's balance in that unit before anything is billed in
    money. Taken from the plan; read-only here."""
