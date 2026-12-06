# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .cancellation_reason import CancellationReason


@dataclasses.dataclass(kw_only=True)
class CancellationSession(BaseModel):
    """The flow started for a subscription."""

    enabled: bool
    """`false` when there is no flow to run for this subscription: cancel it directly."""

    reasons: list[CancellationReason]
    """Empty when `enabled` is false."""

    id: str | None = None
    """The session (`rses_…`), when `enabled`."""
