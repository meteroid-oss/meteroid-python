# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .rate_card import RateCard


@dataclasses.dataclass(kw_only=True)
class RatesSet(BaseModel):
    """What a batch of rates did, and the card as of its day."""

    inserted: int
    """Rates added."""

    rate_card: RateCard
    """The card as of the batch's day."""

    removed: int
    """Keys removed."""

    replaced: int
    """Scheduled rates the batch replaced or withdrew."""

    unchanged: int
    """Rates already in force, or already there: left as they were."""
