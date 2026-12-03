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
            "PERCENTAGE": PercentageDiscount,
            "FIXED": FixedDiscount,
            "CREDIT": CreditDiscount,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

CouponDiscountParam: t.TypeAlias = (
    PercentageDiscountParam | FixedDiscountParam | CreditDiscountParam
)
"""The JSON of a :data:`CouponDiscount` variant as a dict, its `type` naming it: methods take either."""
