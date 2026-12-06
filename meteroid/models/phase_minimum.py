# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .phase_minimum_amount_variant import (
    PhaseMinimumAmountVariant,
    PhaseMinimumAmountVariantParam,
)
from .phase_minimum_ended_variant import (
    PhaseMinimumEndedVariant,
    PhaseMinimumEndedVariantParam,
)
from .phase_minimum_kept_variant import (
    PhaseMinimumKeptVariant,
    PhaseMinimumKeptVariantParam,
)

PhaseMinimum: t.TypeAlias = t.Annotated[
    PhaseMinimumKeptVariant
    | PhaseMinimumEndedVariant
    | PhaseMinimumAmountVariant
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "kept": PhaseMinimumKeptVariant,
            "ended": PhaseMinimumEndedVariant,
            "amount": PhaseMinimumAmountVariant,
        },
    ),
]
"""The minimum commitment a phase bills.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

PhaseMinimumParam: t.TypeAlias = (
    PhaseMinimumKeptVariantParam
    | PhaseMinimumEndedVariantParam
    | PhaseMinimumAmountVariantParam
)
"""The JSON of a :data:`PhaseMinimum` variant as a dict, its `type` naming it: methods take either."""
