# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CouponAppliesTo(BaseModel):
    """What a coupon may be redeemed with. Neither plans nor add-ons: anything. Scoped to add-ons
    only, it discounts their lines alone. A coupon giving an offer is scoped to plans only."""

    add_ons: list[str] | None = None
    """By code (id or code on input)."""

    plans: list[str] | None = None
    """By code (id or code on input)."""


class CouponAppliesToParam(t.TypedDict, total=False):
    """The JSON of :class:`CouponAppliesTo` as a dict, keyed by its JSON names: methods take either."""

    add_ons: list[str]
    """By code (id or code on input)."""

    plans: list[str]
    """By code (id or code on input)."""
