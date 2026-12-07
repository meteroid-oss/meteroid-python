# this file is @generated
from __future__ import annotations

import dataclasses
import datetime as _datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class TimelineInvoice(BaseModel):
    """An invoice the timeline projects."""

    date: _datetime.date

    total: int
    """Minor units."""
