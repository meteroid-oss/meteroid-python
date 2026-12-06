# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_unit_ref import CreditUnitRef
    from .denomination import Denomination
    from .metric_ref import MetricRef
    from .rate_card_id import RateCardId
    from .unmatched import Unmatched


@dataclasses.dataclass(kw_only=True)
class RateCardSummary(BaseModel):
    """A rate card as lists read it, without its rates: read a card for them."""

    archived: bool
    """Archived: it prices no new charge; the prices it rates keep rating."""

    code: str

    created_at: datetime

    denomination: Denomination

    dimensions: list[str]
    """The event properties a rate's `key` matches, in its order."""

    id: RateCardId

    metric: MetricRef
    """The metric rated."""

    name: str

    on_unmatched: Unmatched
    """What usage no key matches does: `hold` keeps the invoice waiting until it is rated,
    `ignore` leaves it unbilled."""

    unit_size: Decimal
    """Rates are per this many units (1000000: per 1M tokens)."""

    credit_unit: CreditUnitRef | None = None
    """The credit unit the rates are in, on a `credit_unit` card."""
