# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import date

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class GrantDates(BaseModel):
    """A grant's dates on the subscription."""

    end_date: date | None
    """Exclusive; null when it lasts as long as the subscription or counts invoices."""

    start_date: date
    """Its first day."""
