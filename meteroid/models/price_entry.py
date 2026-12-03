# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .existing_price_ref import ExistingPriceRef, ExistingPriceRefParam
from .price_input import PriceInput, PriceInputParam

PriceEntry: t.TypeAlias = t.Annotated[
    ExistingPriceRef | PriceInput | UnknownVariant,
    Discriminator(
        "type",
        {
            "EXISTING": ExistingPriceRef,
            "NEW": PriceInput,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

PriceEntryParam: t.TypeAlias = ExistingPriceRefParam | PriceInputParam
"""The JSON of a :data:`PriceEntry` variant as a dict, its `type` naming it: methods take either."""
