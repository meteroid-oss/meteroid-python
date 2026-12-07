# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import date

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CurrentPeriod(BaseModel):
    """The billing period the subscription is in."""

    start: date
    """Its first day."""

    end: date | None = None
    """Exclusive; none for a subscription not billed by period yet."""
