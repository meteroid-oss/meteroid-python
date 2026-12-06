# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .request_add_on import RequestAddOn, RequestAddOnParam
from .request_feature import RequestFeature, RequestFeatureParam
from .request_plan import RequestPlan, RequestPlanParam
from .request_product import RequestProduct, RequestProductParam

CreateFeatureRequestItem: t.TypeAlias = t.Annotated[
    RequestFeature | RequestPlan | RequestAddOn | RequestProduct | UnknownVariant,
    Discriminator(
        "type",
        {
            "feature": RequestFeature,
            "plan": RequestPlan,
            "add_on": RequestAddOn,
            "product": RequestProduct,
        },
    ),
]
"""What to ask for: a feature, a plan, an add-on or a product.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

CreateFeatureRequestItemParam: t.TypeAlias = (
    RequestFeatureParam | RequestPlanParam | RequestAddOnParam | RequestProductParam
)
"""The JSON of a :data:`CreateFeatureRequestItem` variant as a dict, its `type` naming it: methods take either."""
