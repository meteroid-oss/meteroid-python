# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .requested_add_on import RequestedAddOn
from .requested_feature import RequestedFeature
from .requested_plan import RequestedPlan
from .requested_product import RequestedProduct

FeatureRequestItem: t.TypeAlias = t.Annotated[
    RequestedFeature
    | RequestedPlan
    | RequestedAddOn
    | RequestedProduct
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "feature": RequestedFeature,
            "plan": RequestedPlan,
            "add_on": RequestedAddOn,
            "product": RequestedProduct,
        },
    ),
]
"""What a request asks for: a feature, a plan, an add-on or a product.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""
