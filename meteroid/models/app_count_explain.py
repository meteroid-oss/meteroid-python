# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AppCountExplain(BaseModel):
    """A limit counted by your app, per path: the exact count, the last set, and the adds since."""

    adds_since: int

    adds_sum: Decimal

    count: Decimal

    path: str

    last_add_at: datetime | None = None

    last_set_at: datetime | None = None

    last_set_key: str | None = None

    last_set_value: Decimal | None = None
