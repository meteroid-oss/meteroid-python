# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_unit_ref import CreditUnitRef
    from .denomination import Denomination
    from .metric_ref import MetricRef
    from .rate import Rate
    from .rate_card_id import RateCardId
    from .unmatched import Unmatched


@dataclasses.dataclass(kw_only=True)
class RateCard(BaseModel):
    """Dated rates of a metric's usage by its dimensions: each usage event is rated by the key its
    dimensions' values match. What it rates is fixed once created."""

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

    at: date
    """The day `rates` are in force on."""

    rates: list[Rate]
    """The rate of each key and currency in force on `at`."""

    scheduled: list[Rate]
    """The changes dated after `at`."""

    credit_unit: CreditUnitRef | None = None
    """The credit unit the rates are in, on a `credit_unit` card."""
