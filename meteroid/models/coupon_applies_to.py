# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_charge_kind import CouponChargeKind


@dataclasses.dataclass(kw_only=True)
class CouponAppliesTo(BaseModel):
    """What a coupon may be redeemed with, and the charges it discounts. Neither plans nor add-ons:
    anything. Scoped to add-ons only, it discounts their lines alone. A coupon giving an offer is
    scoped to plans only."""

    add_ons: list[str] | None = None
    """By code (id or code on input)."""

    charge_kinds: list[CouponChargeKind] | None = None
    """The kinds of charge alone its discount takes off ("fixed fees only"); neither these nor
    `products`: every charge. Not with `products`."""

    plans: list[str] | None = None
    """By code (id or code on input)."""

    products: list[str] | None = None
    """The products whose charges alone its discount takes off, by code (id or code on input).
    Not with `charge_kinds`."""


class CouponAppliesToParam(t.TypedDict, total=False):
    """The JSON of :class:`CouponAppliesTo` as a dict, keyed by its JSON names: methods take either."""

    add_ons: list[str]
    """By code (id or code on input)."""

    charge_kinds: list[CouponChargeKind]
    """The kinds of charge alone its discount takes off ("fixed fees only"); neither these nor
    `products`: every charge. Not with `products`."""

    plans: list[str]
    """By code (id or code on input)."""

    products: list[str]
    """The products whose charges alone its discount takes off, by code (id or code on input).
    Not with `charge_kinds`."""
