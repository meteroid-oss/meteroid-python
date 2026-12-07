# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .dimension_rates_model import DimensionRatesModel, DimensionRatesModelParam
from .dynamic_model import DynamicModel, DynamicModelParam
from .flat_model import FlatModel, FlatModelParam
from .graduated_model import GraduatedModel, GraduatedModelParam
from .legacy_model import LegacyModel, LegacyModelParam
from .levels_model import LevelsModel, LevelsModelParam
from .package_model import PackageModel, PackageModelParam
from .per_unit_model import PerUnitModel, PerUnitModelParam
from .percentage_model import PercentageModel, PercentageModelParam
from .rate_card_model import RateCardModel, RateCardModelParam
from .volume_model import VolumeModel, VolumeModelParam

PriceModel: t.TypeAlias = t.Annotated[
    PerUnitModel
    | GraduatedModel
    | VolumeModel
    | PackageModel
    | FlatModel
    | DimensionRatesModel
    | RateCardModel
    | LevelsModel
    | PercentageModel
    | DynamicModel
    | LegacyModel
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "per_unit": PerUnitModel,
            "graduated": GraduatedModel,
            "volume": VolumeModel,
            "package": PackageModel,
            "flat": FlatModel,
            "dimension_rates": DimensionRatesModel,
            "rate_card": RateCardModel,
            "levels": LevelsModel,
            "percentage": PercentageModel,
            "dynamic": DynamicModel,
            "legacy": LegacyModel,
        },
    ),
]
"""How a price turns the quantity into an amount, by `type`. `flat` prices a quantity of 1
only; `dimension_rates`, `rate_card`, `levels`, `percentage` and `dynamic` price metered
usage only.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

PriceModelParam: t.TypeAlias = (
    PerUnitModelParam
    | GraduatedModelParam
    | VolumeModelParam
    | PackageModelParam
    | FlatModelParam
    | DimensionRatesModelParam
    | RateCardModelParam
    | LevelsModelParam
    | PercentageModelParam
    | DynamicModelParam
    | LegacyModelParam
)
"""The JSON of a :data:`PriceModel` variant as a dict, its `type` naming it: methods take either."""
