# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class FixedQuantity(BaseModel):
    """A count set on the plan: the same for every subscription."""

    type: t.Literal["fixed"] = "fixed"
    """`fixed`: names this variant of `Quantity`."""

    value: Decimal
    """A whole number of units, 1 or more."""


class FixedQuantityParam(t.TypedDict):
    """The JSON of :class:`FixedQuantity` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["fixed"]
    """`fixed`: names this variant of `Quantity`."""

    value: Decimal
    """A whole number of units, 1 or more."""
