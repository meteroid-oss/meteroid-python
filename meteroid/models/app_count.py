# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .feature_ref import FeatureRef
    from .level_resource import LevelResource


@dataclasses.dataclass(kw_only=True)
class AppCount(BaseModel):
    """The count after a report."""

    applied: bool
    """False for a report older than the last `set`: recorded, and changing nothing."""

    count: Decimal

    feature: FeatureRef

    replayed: bool
    """The store had the key: its first answer, nothing applied again."""

    resource: LevelResource | None = None
    """The resource counted; absent for the customer as a whole."""
