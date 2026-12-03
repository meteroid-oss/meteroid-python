# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .boolean_feature_type import BooleanFeatureType, BooleanFeatureTypeParam
from .config_feature_type import ConfigFeatureType, ConfigFeatureTypeParam
from .metered_feature_type import MeteredFeatureType, MeteredFeatureTypeParam

FeatureType: t.TypeAlias = t.Annotated[
    BooleanFeatureType | MeteredFeatureType | ConfigFeatureType | UnknownVariant,
    Discriminator(
        "type",
        {
            "BOOLEAN": BooleanFeatureType,
            "METERED": MeteredFeatureType,
            "CONFIG": ConfigFeatureType,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

FeatureTypeParam: t.TypeAlias = (
    BooleanFeatureTypeParam | MeteredFeatureTypeParam | ConfigFeatureTypeParam
)
"""The JSON of a :data:`FeatureType` variant as a dict, its `type` naming it: methods take either."""
