# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PaymentCard(BaseModel):
    """A card's details, as its provider tells them."""

    brand: str | None = None

    exp_month: int | None = None
    """1 to 12."""

    exp_year: int | None = None

    last4: str | None = None
    """Its last four digits."""
