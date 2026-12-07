# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PerUnitModel(BaseModel):
    """Every unit at one price."""

    type: t.Literal["per_unit"] = "per_unit"
    """`per_unit`: names this variant of `PriceModel`."""

    unit_price: Decimal
    """Per unit, a decimal string in the currency's major unit. Negative only on metered usage
    priced in money: a reversal, billed as a negative line."""


class PerUnitModelParam(t.TypedDict):
    """The JSON of :class:`PerUnitModel` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["per_unit"]
    """`per_unit`: names this variant of `PriceModel`."""

    unit_price: Decimal
    """Per unit, a decimal string in the currency's major unit. Negative only on metered usage
    priced in money: a reversal, billed as a negative line."""
