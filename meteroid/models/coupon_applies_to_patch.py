# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .coupon_charge_kind import CouponChargeKind


@dataclasses.dataclass(kw_only=True)
class CouponAppliesToPatch(BaseModel):
    """A merge patch of the scope: a list sent replaces it."""

    add_ons: list[str] | None | Unset = UNSET
    """The add-ons, by id or code; replaces the list."""

    charge_kinds: list[CouponChargeKind] | None | Unset = UNSET
    """Sent alone or with `products`, the charges it discounts are what was sent; past
    redemptions keep theirs."""

    plans: list[str] | None | Unset = UNSET
    """The plans, by id or code; replaces the list."""

    products: list[str] | None | Unset = UNSET
    """The products, by id or code; see `charge_kinds`."""


class CouponAppliesToPatchParam(t.TypedDict, total=False):
    """The JSON of :class:`CouponAppliesToPatch` as a dict, keyed by its JSON names: methods take either."""

    add_ons: list[str] | None
    """The add-ons, by id or code; replaces the list."""

    charge_kinds: list[CouponChargeKind] | None
    """Sent alone or with `products`, the charges it discounts are what was sent; past
    redemptions keep theirs."""

    plans: list[str] | None
    """The plans, by id or code; replaces the list."""

    products: list[str] | None
    """The products, by id or code; see `charge_kinds`."""
