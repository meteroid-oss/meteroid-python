# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .plan_catalog_offer import PlanCatalogOffer, PlanCatalogOfferParam
from .plan_own_offer import PlanOwnOffer, PlanOwnOfferParam

PlanOfferInput: t.TypeAlias = t.Annotated[
    PlanOwnOffer | PlanCatalogOffer | UnknownVariant,
    Discriminator(
        "type",
        {
            "own": PlanOwnOffer,
            "catalog": PlanCatalogOffer,
        },
    ),
]
"""A plan's start offer written: its own, or a catalog offer.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

PlanOfferInputParam: t.TypeAlias = PlanOwnOfferParam | PlanCatalogOfferParam
"""The JSON of a :data:`PlanOfferInput` variant as a dict, its `type` naming it: methods take either."""
