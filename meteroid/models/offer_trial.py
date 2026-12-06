# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .plan_ref import PlanRef
    from .trial_at_end import TrialAtEnd
    from .trial_missing_payment_method import TrialMissingPaymentMethod
    from .trial_payment_method import TrialPaymentMethod


@dataclasses.dataclass(kw_only=True)
class OfferTrial(BaseModel):
    """An offer's trial: a free period before billing, and what its end does."""

    at_end: TrialAtEnd

    days: int
    """Its length in days."""

    entitlements_from: PlanRef | None
    """The plan whose entitlements it gives over the subscription's own (a reverse trial); null:
    the subscription's plan's."""

    missing_payment_method: TrialMissingPaymentMethod

    payment_method: TrialPaymentMethod
