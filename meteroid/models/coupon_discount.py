# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .credit_discount import CreditDiscount, CreditDiscountParam
from .fixed_discount import FixedDiscount, FixedDiscountParam
from .percentage_discount import PercentageDiscount, PercentageDiscountParam

CouponDiscount: t.TypeAlias = t.Annotated[
    PercentageDiscount | FixedDiscount | CreditDiscount | UnknownVariant,
    Discriminator(
        "type",
        {
            "percentage": PercentageDiscount,
            "fixed": FixedDiscount,
            "credit": CreditDiscount,
        },
    ),
]
"""What a coupon takes off: a `percentage` or a `fixed` amount off each invoice it discounts (the
subscription's period invoices, never a change's adjustment invoice: an add-on, seats or a
plan change bought mid-period), or promotional `credit` added to the customer's balance.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

CouponDiscountParam: t.TypeAlias = (
    PercentageDiscountParam | FixedDiscountParam | CreditDiscountParam
)
"""The JSON of a :data:`CouponDiscount` variant as a dict, its `type` naming it: methods take either."""
