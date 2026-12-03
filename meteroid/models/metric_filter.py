# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .metric_filter_operator import (
        MetricFilterOperator,
        MetricFilterOperatorLiteral,
    )


@dataclasses.dataclass(kw_only=True)
class MetricFilter(BaseModel):
    """A pre-aggregation filter: only events whose `property` matches feed the metric's
    aggregation. Distinct from a segmentation dimension (which splits pricing). Multiple
    filters are ANDed."""

    op: MetricFilterOperator

    property: str

    values: list[str]


class MetricFilterParam(t.TypedDict):
    """The JSON of :class:`MetricFilter` as a dict, keyed by its JSON names: methods take either."""

    op: MetricFilterOperator | MetricFilterOperatorLiteral

    property: str

    values: list[str]
