# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ReportedMilestone(BaseModel):
    """The `ReportedMilestone` object."""

    code: str

    created: bool
    """False when the customer had already reached it: the first stamp is kept."""

    reached_at: datetime
