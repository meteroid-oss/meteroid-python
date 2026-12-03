# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .metric_dimension import MetricDimension, MetricDimensionParam


@dataclasses.dataclass(kw_only=True)
class DoubleSegmentationMatrix(BaseModel):
    """The `DoubleSegmentationMatrix` object."""

    dimension1: MetricDimension

    dimension2: MetricDimension

    type: t.Literal["DOUBLE"] = "DOUBLE"


class DoubleSegmentationMatrixParam(t.TypedDict):
    """The JSON of :class:`DoubleSegmentationMatrix` as a dict, keyed by its JSON names: methods take either."""

    dimension1: MetricDimension | MetricDimensionParam

    dimension2: MetricDimension | MetricDimensionParam

    type: t.Literal["DOUBLE"]
