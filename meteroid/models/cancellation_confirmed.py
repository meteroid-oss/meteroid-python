# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import date

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CancellationConfirmed(BaseModel):
    """The subscription set to cancel."""

    effective_date: date
    """The last day of service."""
