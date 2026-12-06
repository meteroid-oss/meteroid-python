# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class LevelsMore(BaseModel):
    """Where the levels lead past their largest: sales."""

    contact_url: str | None = None
    """Where to contact sales."""

    plan_name: str | None = None
    """The sales-led plan of the ladder it leads to; none when it is the card's own."""
