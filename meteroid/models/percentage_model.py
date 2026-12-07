# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PercentageModel(BaseModel):
    """A share of the amount the metric sums (payment volume), in major units of the price currency.
    A free tier is a credit the plan grants."""

    percent: Decimal
    """2.9 for 2.9%, from 0 to 100."""

    type: t.Literal["percentage"] = "percentage"
    """`percentage`: names this variant of `PriceModel`."""


class PercentageModelParam(t.TypedDict):
    """The JSON of :class:`PercentageModel` as a dict, keyed by its JSON names: methods take either."""

    percent: Decimal
    """2.9 for 2.9%, from 0 to 100."""

    type: t.Literal["percentage"]
    """`percentage`: names this variant of `PriceModel`."""
