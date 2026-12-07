# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class Money(BaseModel):
    """An amount in minor units of its currency."""

    amount: int
    """In minor units: `4900` is 49.00."""

    currency: str
    """ISO 4217."""
