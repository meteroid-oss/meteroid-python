# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RolloutCounts(BaseModel):
    """How many of its subscriptions stand where."""

    applied: int

    blocked: int

    changed: int

    failed: int

    left_out: int

    notices_sent: int

    preparing: int
    """Being prepared, on its current settings."""

    ready: int

    sales_led: int

    self_serve: int

    superseded: int

    to_review: int
    """Ready, waiting for their owner's decision."""

    total: int

    withdrawn: int

    written: int
