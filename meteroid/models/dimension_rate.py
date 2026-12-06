# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class DimensionRate(BaseModel):
    """A rate of a dimension rates price: the usage whose dimensions match `key`, at `unit_price`."""

    key: list[str]
    """A pattern per dimension, in the order of the price's `dimensions`: a value, a prefix
    ending in `*`, or `*`. Two rates never share a key."""

    unit_price: Decimal
    """Per `unit_size` units, a decimal string in the currency's major unit."""

    label: str | None = None
    """A name for the rate, kept with it."""


class _DimensionRateParamRequired(t.TypedDict):
    key: list[str]
    """A pattern per dimension, in the order of the price's `dimensions`: a value, a prefix
    ending in `*`, or `*`. Two rates never share a key."""

    unit_price: Decimal
    """Per `unit_size` units, a decimal string in the currency's major unit."""


class DimensionRateParam(_DimensionRateParamRequired, total=False):
    """The JSON of :class:`DimensionRate` as a dict, keyed by its JSON names: methods take either."""

    label: str | None
    """A name for the rate, kept with it."""
