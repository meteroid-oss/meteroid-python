# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .ingest_rejection import IngestRejection


@dataclasses.dataclass(kw_only=True)
class IngestEventsResult(BaseModel):
    """What became of a batch: every event not in `rejected` is accepted."""

    accepted: int
    """How many events were accepted. A copy of an event already received counts: it is
    ignored when stored."""

    rejected: list[IngestRejection]
    """The events rejected, in the batch's order; empty when none is."""
