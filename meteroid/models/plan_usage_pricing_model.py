# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .dimension_rates_plan_pricing import (
    DimensionRatesPlanPricing,
    DimensionRatesPlanPricingParam,
)
from .matrix_plan_pricing import MatrixPlanPricing, MatrixPlanPricingParam
from .package_plan_pricing import PackagePlanPricing, PackagePlanPricingParam
from .per_unit_plan_pricing import PerUnitPlanPricing, PerUnitPlanPricingParam
from .percentage_pricing import PercentagePricing, PercentagePricingParam
from .plan_usage_pricing_model_dynamic import (
    PlanUsagePricingModelDynamic,
    PlanUsagePricingModelDynamicParam,
)
from .rate_card_plan_pricing import RateCardPlanPricing, RateCardPlanPricingParam
from .tiered_plan_pricing import TieredPlanPricing, TieredPlanPricingParam
from .volume_plan_pricing import VolumePlanPricing, VolumePlanPricingParam

PlanUsagePricingModel: t.TypeAlias = t.Annotated[
    PerUnitPlanPricing
    | TieredPlanPricing
    | VolumePlanPricing
    | PackagePlanPricing
    | MatrixPlanPricing
    | RateCardPlanPricing
    | DimensionRatesPlanPricing
    | PercentagePricing
    | PlanUsagePricingModelDynamic
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "PER_UNIT": PerUnitPlanPricing,
            "TIERED": TieredPlanPricing,
            "VOLUME": VolumePlanPricing,
            "PACKAGE": PackagePlanPricing,
            "MATRIX": MatrixPlanPricing,
            "RATE_CARD": RateCardPlanPricing,
            "DIMENSION_RATES": DimensionRatesPlanPricing,
            "PERCENTAGE": PercentagePricing,
            "DYNAMIC": PlanUsagePricingModelDynamic,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

PlanUsagePricingModelParam: t.TypeAlias = (
    PerUnitPlanPricingParam
    | TieredPlanPricingParam
    | VolumePlanPricingParam
    | PackagePlanPricingParam
    | MatrixPlanPricingParam
    | RateCardPlanPricingParam
    | DimensionRatesPlanPricingParam
    | PercentagePricingParam
    | PlanUsagePricingModelDynamicParam
)
"""The JSON of a :data:`PlanUsagePricingModel` variant as a dict, its `type` naming it: methods take either."""
