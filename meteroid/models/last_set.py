# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class LastSet(BaseModel):
    """The last `set` of a count."""

    at: datetime

    count: Decimal

    key: str | None = None
