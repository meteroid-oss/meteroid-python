# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .phase_add_on import PhaseAddOn
    from .phase_charge import PhaseCharge
    from .phase_minimum import PhaseMinimum
    from .phase_promotion import PhasePromotion
    from .phase_seat_floor import PhaseSeatFloor
    from .subscription_phase_id import SubscriptionPhaseId


@dataclasses.dataclass(kw_only=True)
class Phase(BaseModel):
    """A dated stretch of the subscription with its own terms."""

    add_ons: list[PhaseAddOn]

    charges: list[PhaseCharge]

    end_date: date | None
    """The next phase's start; none for the last."""

    id: SubscriptionPhaseId

    label: str | None

    min_seats: list[PhaseSeatFloor]

    minimum: PhaseMinimum

    promotions: list[PhasePromotion]

    prorated: bool

    sequence: int

    start_date: date

    option: str | None = None

    plan_version: str | None = None
