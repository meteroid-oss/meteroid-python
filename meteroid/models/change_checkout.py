# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ChangeCheckout(BaseModel):
    """The checkout selling a `checkout_required` change."""

    id: str

    url: str
    """The hosted checkout page to send the customer to."""
