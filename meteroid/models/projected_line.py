# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import date

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ProjectedLine(BaseModel):
    """The `ProjectedLine` object."""

    amount: int
    """Minor units."""

    end_date: date
    """Exclusive."""

    name: str

    start_date: date
