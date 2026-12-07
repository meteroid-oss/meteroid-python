# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .phase_credit import PhaseCredit, PhaseCreditParam
from .phase_discount import PhaseDiscount, PhaseDiscountParam
from .phase_entitlement import PhaseEntitlement, PhaseEntitlementParam

PhasePromotion: t.TypeAlias = t.Annotated[
    PhaseDiscount | PhaseCredit | PhaseEntitlement | UnknownVariant,
    Discriminator(
        "type",
        {
            "discount": PhaseDiscount,
            "credit": PhaseCredit,
            "entitlement": PhaseEntitlement,
        },
    ),
]
"""A promotion over a phase, as written.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

PhasePromotionParam: t.TypeAlias = (
    PhaseDiscountParam | PhaseCreditParam | PhaseEntitlementParam
)
"""The JSON of a :data:`PhasePromotion` variant as a dict, its `type` naming it: methods take either."""
