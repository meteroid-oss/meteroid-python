# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RatePricing(BaseModel):
    """The `RatePricing` object."""

    rate: Decimal

    type: t.Literal["RATE"] = "RATE"


class RatePricingParam(t.TypedDict):
    """The JSON of :class:`RatePricing` as a dict, keyed by its JSON names: methods take either."""

    rate: Decimal

    type: t.Literal["RATE"]
