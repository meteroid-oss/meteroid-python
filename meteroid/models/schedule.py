# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .scheduled_change import ScheduledChange


@dataclasses.dataclass(kw_only=True)
class Schedule(BaseModel):
    """The changes of a subscription waiting for their date."""

    changes: list[ScheduledChange]
    """Soonest first."""
