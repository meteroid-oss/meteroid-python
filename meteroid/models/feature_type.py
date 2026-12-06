# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .boolean_feature import BooleanFeature, BooleanFeatureParam
from .limit_feature import LimitFeature, LimitFeatureParam
from .value_feature import ValueFeature, ValueFeatureParam

FeatureType: t.TypeAlias = t.Annotated[
    BooleanFeature | ValueFeature | LimitFeature | UnknownVariant,
    Discriminator(
        "type",
        {
            "boolean": BooleanFeature,
            "value": ValueFeature,
            "limit": LimitFeature,
        },
    ),
]
"""What a feature is. Its type, `value_type`, `counted_by`, `metric` and `credit_unit` are fixed
once created.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

FeatureTypeParam: t.TypeAlias = (
    BooleanFeatureParam | ValueFeatureParam | LimitFeatureParam
)
"""The JSON of a :data:`FeatureType` variant as a dict, its `type` naming it: methods take either."""
