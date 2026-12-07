# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AlertPeriod(BaseModel):
    """The period an alert was measured over; `end` absent for one that never ends."""

    start: datetime

    end: datetime | None = None
