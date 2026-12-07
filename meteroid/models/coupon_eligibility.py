# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_property_match import CouponPropertyMatch, CouponPropertyMatchParam


@dataclasses.dataclass(kw_only=True)
class CouponEligibility(BaseModel):
    """Who may redeem it: every condition set must hold."""

    countries: list[str] | None = None
    """ISO 3166-1 alpha-2 of the customer's billing address; empty: any country."""

    properties: list[CouponPropertyMatch] | None = None
    """Custom property values the customer holds, each condition holding; empty: any."""


class CouponEligibilityParam(t.TypedDict, total=False):
    """The JSON of :class:`CouponEligibility` as a dict, keyed by its JSON names: methods take either."""

    countries: list[str]
    """ISO 3166-1 alpha-2 of the customer's billing address; empty: any country."""

    properties: t.Sequence[CouponPropertyMatch | CouponPropertyMatchParam]
    """Custom property values the customer holds, each condition holding; empty: any."""
