# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .phase_add_on import PhaseAddOn, PhaseAddOnParam
    from .phase_charge import PhaseCharge, PhaseChargeParam
    from .phase_minimum import PhaseMinimum, PhaseMinimumParam
    from .phase_plan import PhasePlan, PhasePlanParam
    from .phase_promotion_input import PhasePromotionInput, PhasePromotionInputParam
    from .phase_seat_floor import PhaseSeatFloor, PhaseSeatFloorParam


@dataclasses.dataclass(kw_only=True)
class CreatePhase(BaseModel):
    """A phase of a new subscription, starting `offset_months` after its billing start. What it
    changes is stated against what the subscription is sold, not against the previous phase;
    plan charges are named by `plan_charge`. A live subscription's timeline dates each phase
    (`start_date`)."""

    offset_months: int
    """Months from the billing start, a whole number of every period its charges bill on; 0
    prices the subscription from its start."""

    add_ons: t.Sequence[PhaseAddOn | PhaseAddOnParam] | None = None

    charges: t.Sequence[PhaseCharge | PhaseChargeParam] | None = None
    """Every charge the phase prices, adds or removes: one it leaves out bills as sold."""

    label: str | None | Unset = UNSET

    min_seats: t.Sequence[PhaseSeatFloor | PhaseSeatFloorParam] | None = None
    """The least seats billed over the phase. A floor the phase at `offset_months: 0` sets is
    not carried: every later phase, up to one switching plan, states its own (the same one to
    keep it), else the phases are refused."""

    minimum: PhaseMinimum | PhaseMinimumParam | None = None

    plan: PhasePlan | PhasePlanParam | None | Unset = UNSET
    """A later phase only."""

    promotions: t.Sequence[PhasePromotionInput | PhasePromotionInputParam] | None = None


class _CreatePhaseParamRequired(t.TypedDict):
    offset_months: int
    """Months from the billing start, a whole number of every period its charges bill on; 0
    prices the subscription from its start."""


class CreatePhaseParam(_CreatePhaseParamRequired, total=False):
    """The JSON of :class:`CreatePhase` as a dict, keyed by its JSON names: methods take either."""

    add_ons: t.Sequence[PhaseAddOn | PhaseAddOnParam]

    charges: t.Sequence[PhaseCharge | PhaseChargeParam]
    """Every charge the phase prices, adds or removes: one it leaves out bills as sold."""

    label: str | None

    min_seats: t.Sequence[PhaseSeatFloor | PhaseSeatFloorParam]
    """The least seats billed over the phase. A floor the phase at `offset_months: 0` sets is
    not carried: every later phase, up to one switching plan, states its own (the same one to
    keep it), else the phases are refused."""

    minimum: PhaseMinimum | PhaseMinimumParam

    plan: PhasePlan | PhasePlanParam | None
    """A later phase only."""

    promotions: t.Sequence[PhasePromotionInput | PhasePromotionInputParam]
