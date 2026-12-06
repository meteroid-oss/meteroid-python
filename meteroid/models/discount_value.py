# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .fixed_discount import FixedDiscount, FixedDiscountParam
from .percentage_discount import PercentageDiscount, PercentageDiscountParam

DiscountValue: t.TypeAlias = t.Annotated[
    PercentageDiscount | FixedDiscount | UnknownVariant,
    Discriminator(
        "type",
        {
            "percentage": PercentageDiscount,
            "fixed": FixedDiscount,
        },
    ),
]
"""What a discount takes off each invoice: a `percentage`, or a `fixed` amount.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

DiscountValueParam: t.TypeAlias = PercentageDiscountParam | FixedDiscountParam
"""The JSON of a :data:`DiscountValue` variant as a dict, its `type` naming it: methods take either."""
