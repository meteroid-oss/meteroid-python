# this file is @generated
from __future__ import annotations

import dataclasses
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RenewalTerm(BaseModel):
    """How the contract term renews."""

    auto_renew: bool

    notice_days: int
    """Days before the term's end an opt-out is still taken."""

    renewal_months: int

    uplift_percent: Decimal | None = None
    """Percent added at the renewal to each fee priced by one amount."""
