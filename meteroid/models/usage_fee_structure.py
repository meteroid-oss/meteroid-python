# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billable_metric_id import BillableMetricId
    from .usage_model_enum import UsageModelEnum, UsageModelEnumLiteral


@dataclasses.dataclass(kw_only=True)
class UsageFeeStructure(BaseModel):
    """The `UsageFeeStructure` object."""

    metric_id: BillableMetricId

    model: UsageModelEnum

    type: t.Literal["USAGE"] = "USAGE"


class UsageFeeStructureParam(t.TypedDict):
    """The JSON of :class:`UsageFeeStructure` as a dict, keyed by its JSON names: methods take either."""

    metric_id: BillableMetricId

    model: UsageModelEnum | UsageModelEnumLiteral

    type: t.Literal["USAGE"]
