# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .phase_add_on import PhaseAddOn, PhaseAddOnParam
    from .phase_charge import PhaseCharge, PhaseChargeParam
    from .phase_minimum import PhaseMinimum, PhaseMinimumParam
    from .phase_plan import PhasePlan, PhasePlanParam
    from .phase_promotion import PhasePromotion, PhasePromotionParam
    from .phase_seat_floor import PhaseSeatFloor, PhaseSeatFloorParam


@dataclasses.dataclass(kw_only=True)
class PlanPhase(BaseModel):
    """A phase of a version's template, from `offset_months` after a subscription's billing start.
    The version's own charges are named by product code (`plan_charge`) where the version bills
    the product once, else by id."""

    add_ons: list[PhaseAddOn]

    charges: list[PhaseCharge]

    min_seats: list[PhaseSeatFloor]

    minimum: PhaseMinimum

    offset_months: int

    promotions: list[PhasePromotion]

    label: str | None = None

    plan: PhasePlan | None = None
    """The plan switched to from the phase's start."""


class _PlanPhaseParamRequired(t.TypedDict):
    add_ons: t.Sequence[PhaseAddOn | PhaseAddOnParam]

    charges: t.Sequence[PhaseCharge | PhaseChargeParam]

    min_seats: t.Sequence[PhaseSeatFloor | PhaseSeatFloorParam]

    minimum: PhaseMinimum | PhaseMinimumParam

    offset_months: int

    promotions: t.Sequence[PhasePromotion | PhasePromotionParam]


class PlanPhaseParam(_PlanPhaseParamRequired, total=False):
    """The JSON of :class:`PlanPhase` as a dict, keyed by its JSON names: methods take either."""

    label: str

    plan: PhasePlan | PhasePlanParam
    """The plan switched to from the phase's start."""
