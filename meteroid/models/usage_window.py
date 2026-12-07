# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class UsageWindow(BaseModel):
    """The period a limit counted from events counts usage over."""

    start: datetime

    end: datetime | None = None
    """Exclusive: the next reset. Absent for a limit that never resets."""
