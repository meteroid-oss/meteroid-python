# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CustomerSignalSummary(BaseModel):
    """The `CustomerSignalSummary` object."""

    category: str
    """expansion, risk, contracts or billing."""

    code: str
    """The built-in signal, e.g. `payment_failing` or `usage_collapse`."""

    fired_at: datetime

    id: str
    """One per customer and window, raised then resolved."""

    name: str

    occurred_at: datetime
    """When it was raised, escalated or resolved."""

    severity: str
    """info, warning or critical."""

    window_date: date

    evidence: dict[str, t.Any] | None = None
    """What it measured, by signal."""

    impact: int | None = None
    """The revenue at stake, signed, in `impact_currency`'s minor units."""

    impact_currency: str | None = None

    peak_severity: str | None = None
    """The highest severity it reached."""
