# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import date

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class SpendLimitReached(BaseModel):
    """A spend limit whose usage charges reached its amount (Enterprise edition)."""

    action: str

    amount: int
    """In minor units of `currency`."""

    currency: str

    id: str

    set_by: str

    spend: int
    """Usage charges of the current billing periods, in minor units."""

    resets_at: date | None = None
    """When the earliest current billing period ends."""
