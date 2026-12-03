# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billable_metric_id import BillableMetricId
    from .fee_credit_unit import FeeCreditUnit


@dataclasses.dataclass(kw_only=True)
class CapacityFee(BaseModel):
    """The `CapacityFee` object."""

    included: int

    metric_id: BillableMetricId

    overage_rate: Decimal

    rate: Decimal

    type: t.Literal["CAPACITY"] = "CAPACITY"

    credit_unit: FeeCreditUnit | None = None
    """Set when the overage is priced in a credit unit: `overage_rate` is then a number of
    credits, drawn from the customer's balance in that unit before anything is billed in
    money. Taken from the plan; read-only here."""
