# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .phase_add_on import PhaseAddOn
    from .phase_charge import PhaseCharge
    from .phase_minimum import PhaseMinimum
    from .phase_plan import PhasePlan
    from .phase_promotion import PhasePromotion
    from .phase_seat_floor import PhaseSeatFloor


@dataclasses.dataclass(kw_only=True)
class QuotePhase(BaseModel):
    """A phase of the quote's price schedule, from `offset_months` after the billing start."""

    add_ons: list[PhaseAddOn]

    charges: list[PhaseCharge]

    min_seats: list[PhaseSeatFloor]

    minimum: PhaseMinimum

    offset_months: int

    promotions: list[PhasePromotion]

    label: str | None = None

    plan: PhasePlan | None = None
    """The plan switched to from the phase's start."""
