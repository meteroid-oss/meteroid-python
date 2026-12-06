# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class FlatModel(BaseModel):
    """One price, whatever the quantity (which is 1)."""

    price: Decimal
    """A decimal string in the currency's major unit."""

    type: t.Literal["flat"] = "flat"
    """`flat`: names this variant of `PriceModel`."""


class FlatModelParam(t.TypedDict):
    """The JSON of :class:`FlatModel` as a dict, keyed by its JSON names: methods take either."""

    price: Decimal
    """A decimal string in the currency's major unit."""

    type: t.Literal["flat"]
    """`flat`: names this variant of `PriceModel`."""
