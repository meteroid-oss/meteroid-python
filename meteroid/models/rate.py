# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import date
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class Rate(BaseModel):
    """A key's rate in a currency from a day on."""

    effective_from: date
    """The day it is in force from."""

    key: list[str]
    """A pattern per dimension: a value, a prefix ending in `*`, or `*`."""

    currency: str | None = None
    """Absent on a credit unit card."""

    label: str | None = None
    """A free-text name of the key."""

    rate: Decimal | None = None
    """Absent on a scheduled removal of the key."""
