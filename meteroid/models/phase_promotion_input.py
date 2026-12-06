# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .phase_credit_input import PhaseCreditInput, PhaseCreditInputParam
from .phase_discount_input import PhaseDiscountInput, PhaseDiscountInputParam
from .phase_entitlement_input import PhaseEntitlementInput, PhaseEntitlementInputParam

PhasePromotionInput: t.TypeAlias = t.Annotated[
    PhaseDiscountInput | PhaseCreditInput | PhaseEntitlementInput | UnknownVariant,
    Discriminator(
        "type",
        {
            "discount": PhaseDiscountInput,
            "credit": PhaseCreditInput,
            "entitlement": PhaseEntitlementInput,
        },
    ),
]
"""A promotion over a phase, from its start, for `months` or the whole phase: a `discount`,
promotional `credit` or an `entitlement`. An add-on over a phase is one of its `add_ons`,
never a promotion.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

PhasePromotionInputParam: t.TypeAlias = (
    PhaseDiscountInputParam | PhaseCreditInputParam | PhaseEntitlementInputParam
)
"""The JSON of a :data:`PhasePromotionInput` variant as a dict, its `type` naming it: methods take either."""
