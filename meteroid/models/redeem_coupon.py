# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RedeemCoupon(BaseModel):
    """A coupon's code redeemed on a running subscription."""

    coupon: str
    """The coupon's id (`cou_…`), else its code."""


class RedeemCouponParam(t.TypedDict):
    """The JSON of :class:`RedeemCoupon` as a dict, keyed by its JSON names: methods take either."""

    coupon: str
    """The coupon's id (`cou_…`), else its code."""
