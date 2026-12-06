# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .rollout_contract_cap import RolloutContractCap
    from .rollout_negotiated_prices import RolloutNegotiatedPrices
    from .rollout_review_default import RolloutReviewDefault
    from .rollout_sales_led import RolloutSalesLed


@dataclasses.dataclass(kw_only=True)
class RolloutSettings(BaseModel):
    """How a rollout moves each subscription: dates, prices and who decides."""

    contract_cap: RolloutContractCap

    delay_months: int

    negotiated: RolloutNegotiatedPrices

    notice_days: int
    """Days its customer is told ahead: nothing moves sooner."""

    notify: bool
    """Whether customers are told of their change."""

    ramp: bool
    """Between half the shock line and it, half of each price change first."""

    review_days: int
    """Days an owner has to decide once scheduled."""

    review_default: RolloutReviewDefault

    sales_led: RolloutSalesLed

    cap_percent: Decimal | None = None
    """No price rises more than this percent."""

    shock_percent: int | None = None
    """Over it, a self-serve increase is delayed by `delay_months`; absent: never."""

    start_after: date | None = None
    """Nothing moves before it."""
