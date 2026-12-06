# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RateChange(BaseModel):
    """A key's rate in a currency as a batch changed it, from the batch's day."""

    _JSON_KEYS: t.ClassVar[t.Mapping[str, str]] = {
        "from_": "from",
    }

    key: list[str]
    """A pattern per dimension, in the card's order."""

    currency: str | None = None
    """Absent on a credit unit card."""

    from_: Decimal | None = None
    """The rate the day before; none when the key had none."""

    to: Decimal | None = None
    """Absent: the key is removed from the day."""
