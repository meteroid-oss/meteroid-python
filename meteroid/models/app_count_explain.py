# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .last_set import LastSet
    from .level_resource import LevelResource


@dataclasses.dataclass(kw_only=True)
class AppCountExplain(BaseModel):
    """A limit counted by your app: the count, the last `set` and the adds since."""

    adds_since: int

    adds_sum: Decimal

    count: Decimal

    last_add_at: datetime | None = None

    last_set: LastSet | None = None

    resource: LevelResource | None = None
    """The resource counted; absent for the customer as a whole."""
