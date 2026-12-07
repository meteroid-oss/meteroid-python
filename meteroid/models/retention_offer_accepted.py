# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import date

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RetentionOfferAccepted(BaseModel):
    """The offer applied; the subscription stays."""

    effective_date: date | None = None
    """When the discount or the plan change applies; absent for a contact request."""
