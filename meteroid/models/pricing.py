# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .capacity_pricing import CapacityPricing, CapacityPricingParam
from .extra_recurring_pricing import ExtraRecurringPricing, ExtraRecurringPricingParam
from .one_time_pricing import OneTimePricing, OneTimePricingParam
from .rate_pricing import RatePricing, RatePricingParam
from .slot_pricing import SlotPricing, SlotPricingParam
from .usage_pricing import UsagePricing, UsagePricingParam

Pricing: t.TypeAlias = t.Annotated[
    RatePricing
    | SlotPricing
    | CapacityPricing
    | UsagePricing
    | ExtraRecurringPricing
    | OneTimePricing
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "RATE": RatePricing,
            "SLOT": SlotPricing,
            "CAPACITY": CapacityPricing,
            "USAGE": UsagePricing,
            "EXTRA_RECURRING": ExtraRecurringPricing,
            "ONE_TIME": OneTimePricing,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

PricingParam: t.TypeAlias = (
    RatePricingParam
    | SlotPricingParam
    | CapacityPricingParam
    | UsagePricingParam
    | ExtraRecurringPricingParam
    | OneTimePricingParam
)
"""The JSON of a :data:`Pricing` variant as a dict, its `type` naming it: methods take either."""
