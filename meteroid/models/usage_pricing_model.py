# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .dimension_rates_plan_pricing import (
    DimensionRatesPlanPricing,
    DimensionRatesPlanPricingParam,
)
from .matrix_pricing import MatrixPricing, MatrixPricingParam
from .package_pricing import PackagePricing, PackagePricingParam
from .per_unit_pricing import PerUnitPricing, PerUnitPricingParam
from .percentage_pricing import PercentagePricing, PercentagePricingParam
from .rate_card_pricing import RateCardPricing, RateCardPricingParam
from .tiered_pricing import TieredPricing, TieredPricingParam
from .usage_pricing_model_dynamic import (
    UsagePricingModelDynamic,
    UsagePricingModelDynamicParam,
)
from .volume_pricing import VolumePricing, VolumePricingParam

UsagePricingModel: t.TypeAlias = t.Annotated[
    PerUnitPricing
    | TieredPricing
    | VolumePricing
    | PackagePricing
    | MatrixPricing
    | RateCardPricing
    | DimensionRatesPlanPricing
    | PercentagePricing
    | UsagePricingModelDynamic
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "PER_UNIT": PerUnitPricing,
            "TIERED": TieredPricing,
            "VOLUME": VolumePricing,
            "PACKAGE": PackagePricing,
            "MATRIX": MatrixPricing,
            "RATE_CARD": RateCardPricing,
            "DIMENSION_RATES": DimensionRatesPlanPricing,
            "PERCENTAGE": PercentagePricing,
            "DYNAMIC": UsagePricingModelDynamic,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

UsagePricingModelParam: t.TypeAlias = (
    PerUnitPricingParam
    | TieredPricingParam
    | VolumePricingParam
    | PackagePricingParam
    | MatrixPricingParam
    | RateCardPricingParam
    | DimensionRatesPlanPricingParam
    | PercentagePricingParam
    | UsagePricingModelDynamicParam
)
"""The JSON of a :data:`UsagePricingModel` variant as a dict, its `type` naming it: methods take either."""
