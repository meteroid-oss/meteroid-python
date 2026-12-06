# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PendingQuantity(BaseModel):
    """A count to come: a decrease waiting for the period's end, an increase waiting for its payment
    or for the next period."""

    effective_at: datetime
    """When it applies; possibly past for an increase waiting for its payment."""

    value: Decimal
    """The count once it applies."""
