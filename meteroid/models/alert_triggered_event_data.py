# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date, datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .alert_id import AlertId
    from .customer_id import CustomerId


@dataclasses.dataclass(kw_only=True)
class AlertTriggeredEventData(BaseModel):
    """The `AlertTriggeredEventData` object."""

    alert_id: AlertId

    customer_ids: list[CustomerId]
    """The customers a signal flagged, at most 100."""

    kind: str
    """`monitor` (a metric crossing its condition) or `signal` (customers entering a segment)."""

    metric_key: str

    name: str

    severity: str
    """`INFO`, `WARNING` or `CRITICAL`."""

    summary: str

    triggered_at: datetime

    window_date: date

    value: float | None = None
    """The monitor's value; absent for a signal."""
