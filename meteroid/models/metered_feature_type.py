# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .billable_metric_id import BillableMetricId


@dataclasses.dataclass(kw_only=True)
class MeteredFeatureType(BaseModel):
    """The `MeteredFeatureType` object."""

    metric_id: BillableMetricId

    type: t.Literal["METERED"] = "METERED"


class MeteredFeatureTypeParam(t.TypedDict):
    """The JSON of :class:`MeteredFeatureType` as a dict, keyed by its JSON names: methods take either."""

    metric_id: BillableMetricId

    type: t.Literal["METERED"]
