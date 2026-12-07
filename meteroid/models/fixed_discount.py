# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class FixedDiscount(BaseModel):
    """An amount off each invoice it discounts, in the subscription's currency."""

    amount_decimal: Decimal
    """Positive, in the major unit of `currency`."""

    currency: str
    """ISO 4217."""

    type: t.Literal["fixed"] = "fixed"
    """`fixed`: names this variant of `CouponDiscount`."""

    amounts_decimal: dict[str, Decimal] | None = None
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""


class _FixedDiscountParamRequired(t.TypedDict):
    amount_decimal: Decimal
    """Positive, in the major unit of `currency`."""

    currency: str
    """ISO 4217."""

    type: t.Literal["fixed"]
    """`fixed`: names this variant of `CouponDiscount`."""


class FixedDiscountParam(_FixedDiscountParamRequired, total=False):
    """The JSON of :class:`FixedDiscount` as a dict, keyed by its JSON names: methods take either."""

    amounts_decimal: dict[str, Decimal]
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""
