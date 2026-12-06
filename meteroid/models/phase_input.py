# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .phase_add_on import PhaseAddOn, PhaseAddOnParam
    from .phase_charge import PhaseCharge, PhaseChargeParam
    from .phase_minimum import PhaseMinimum, PhaseMinimumParam
    from .phase_plan import PhasePlan, PhasePlanParam
    from .phase_promotion_input import PhasePromotionInput, PhasePromotionInputParam
    from .phase_seat_floor import PhaseSeatFloor, PhaseSeatFloorParam


@dataclasses.dataclass(kw_only=True)
class PhaseInput(BaseModel):
    """The `PhaseInput` object."""

    start_date: date
    """A renewal of the subscription; any day when `prorated`."""

    add_ons: t.Sequence[PhaseAddOn | PhaseAddOnParam] | None = None
    """Every add-on it adds, prices or removes: one it leaves out is held as before any phase."""

    charges: t.Sequence[PhaseCharge | PhaseChargeParam] | None = None
    """Every charge the phase prices, adds or removes: one it leaves out bills its price before
    any phase."""

    label: str | None | Unset = UNSET

    min_seats: t.Sequence[PhaseSeatFloor | PhaseSeatFloorParam] | None = None

    minimum: PhaseMinimum | PhaseMinimumParam | None = None

    plan: PhasePlan | PhasePlanParam | None | Unset = UNSET

    promotions: t.Sequence[PhasePromotionInput | PhasePromotionInputParam] | None = None
    """Discounts, credit and features over the phase, given as its own offer."""

    prorated: bool | None = None
    """Starts within a period, the period settled on its day."""


class _PhaseInputParamRequired(t.TypedDict):
    start_date: date
    """A renewal of the subscription; any day when `prorated`."""


class PhaseInputParam(_PhaseInputParamRequired, total=False):
    """The JSON of :class:`PhaseInput` as a dict, keyed by its JSON names: methods take either."""

    add_ons: t.Sequence[PhaseAddOn | PhaseAddOnParam]
    """Every add-on it adds, prices or removes: one it leaves out is held as before any phase."""

    charges: t.Sequence[PhaseCharge | PhaseChargeParam]
    """Every charge the phase prices, adds or removes: one it leaves out bills its price before
    any phase."""

    label: str | None

    min_seats: t.Sequence[PhaseSeatFloor | PhaseSeatFloorParam]

    minimum: PhaseMinimum | PhaseMinimumParam

    plan: PhasePlan | PhasePlanParam | None

    promotions: t.Sequence[PhasePromotionInput | PhasePromotionInputParam]
    """Discounts, credit and features over the phase, given as its own offer."""

    prorated: bool
    """Starts within a period, the period settled on its day."""
