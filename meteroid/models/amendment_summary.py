# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AmendmentSummary(BaseModel):
    """The names of what a scheduled amendment adds and removes."""

    added_add_ons: list[str]
    """The names of the add-ons it adds."""

    added_charges: list[str]
    """The names of the charges it adds."""

    removed_add_ons: list[str]
    """The names of the add-ons it removes."""

    removed_charges: list[str]
    """The names of the charges it removes."""
