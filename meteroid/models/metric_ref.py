# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billable_metric_id import BillableMetricId


@dataclasses.dataclass(kw_only=True)
class MetricRef(BaseModel):
    """A metric named by another resource."""

    code: str
    """Its code; its id when the code cannot be read."""

    id: BillableMetricId
    """Its id."""
