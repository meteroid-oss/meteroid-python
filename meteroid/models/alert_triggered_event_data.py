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
    """A monitor crossed its condition, or customers entered a signal's segment."""

    alert: AlertId

    customers: list[CustomerId]
    """The customers a signal flagged, at most 100."""

    kind: str
    """`monitor` or `signal`."""

    metric_key: str

    name: str

    severity: str
    """`INFO`, `WARNING` or `CRITICAL`."""

    summary: str

    triggered_at: datetime

    window_date: date

    value: float | None = None
    """The monitor's value; absent for a signal."""
