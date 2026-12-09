# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CustomCardPrice(BaseModel):
    """A card's price as written: "0.7%", "of what you invoice"."""

    amount: str
    """The big figure: "0.7%", "€15,000", "Custom"."""

    lines: list[str]
    """The lines below, in place of the computed extras."""

    detail: str | None = None
    """The line under it: "per year · up to €3M a year"."""

    detail_hint: str | None = None
    """A tooltip on `detail`."""
