# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CapacityThreshold(BaseModel):
    """The `CapacityThreshold` object."""

    included_amount: int

    per_unit_overage: Decimal

    price: Decimal


class CapacityThresholdParam(t.TypedDict):
    """The JSON of :class:`CapacityThreshold` as a dict, keyed by its JSON names: methods take either."""

    included_amount: int

    per_unit_overage: Decimal

    price: Decimal
