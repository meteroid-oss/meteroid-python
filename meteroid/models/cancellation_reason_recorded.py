# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .presented_retention_offer import PresentedRetentionOffer


@dataclasses.dataclass(kw_only=True)
class CancellationReasonRecorded(BaseModel):
    """The reason recorded."""

    retention_offer: PresentedRetentionOffer | None = None
    """Show it, then accept it or confirm the cancellation. Without one, confirm."""
