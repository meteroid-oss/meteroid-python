# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class DimensionRate(BaseModel):
    """The `DimensionRate` object."""

    key: list[str]
    """A pattern per dimension: a value, a prefix ending in `*`, or `*`."""

    rate: Decimal
    """Per `unit_size` units."""

    label: str | None = None


class _DimensionRateParamRequired(t.TypedDict):
    key: list[str]
    """A pattern per dimension: a value, a prefix ending in `*`, or `*`."""

    rate: Decimal
    """Per `unit_size` units."""


class DimensionRateParam(_DimensionRateParamRequired, total=False):
    """The JSON of :class:`DimensionRate` as a dict, keyed by its JSON names: methods take either."""

    label: str | None
