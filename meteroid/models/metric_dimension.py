# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class MetricDimension(BaseModel):
    """The `MetricDimension` object."""

    key: str

    values: list[str]


class MetricDimensionParam(t.TypedDict):
    """The JSON of :class:`MetricDimension` as a dict, keyed by its JSON names: methods take either."""

    key: str

    values: list[str]
