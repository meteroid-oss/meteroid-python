# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import date

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class Cancellation(BaseModel):
    """A cancellation waiting for its date: revoke it with `POST …/cancel/revoke` (or `DELETE
    …/scheduled-changes/{id}`, the same)."""

    effective_date: date
    """The day the subscription ends."""

    initiated_by_customer: bool
    """Asked by the customer, from the portal, rather than by the tenant."""

    reason: str | None = None
    """The reason sent with it."""
