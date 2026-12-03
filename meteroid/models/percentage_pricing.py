# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PercentagePricing(BaseModel):
    """A share of the amount the metric sums (payment volume), in major units of the price currency."""

    percent: Decimal
    """"2.9" for 2.9%."""

    type: t.Literal["PERCENTAGE"] = "PERCENTAGE"


class PercentagePricingParam(t.TypedDict):
    """The JSON of :class:`PercentagePricing` as a dict, keyed by its JSON names: methods take either."""

    percent: Decimal
    """"2.9" for 2.9%."""

    type: t.Literal["PERCENTAGE"]
