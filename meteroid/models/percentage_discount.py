# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PercentageDiscount(BaseModel):
    """A percentage off each invoice it discounts."""

    percent: Decimal
    """Above 0, at most 100: `"20"` is 20%."""

    type: t.Literal["percentage"] = "percentage"
    """`percentage`: names this variant of `CouponDiscount`."""


class PercentageDiscountParam(t.TypedDict):
    """The JSON of :class:`PercentageDiscount` as a dict, keyed by its JSON names: methods take either."""

    percent: Decimal
    """Above 0, at most 100: `"20"` is 20%."""

    type: t.Literal["percentage"]
    """`percentage`: names this variant of `CouponDiscount`."""
