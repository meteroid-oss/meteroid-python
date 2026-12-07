# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class IngestRejection(BaseModel):
    """An event a batch was ingested without."""

    event_id: str
    """The `event_id` it was sent with."""

    index: int
    """Its position in `events`."""

    message: str
    """Why it is rejected."""

    path: str
    """A JSON pointer to what is refused: the event (`/events/3`) or one of its fields
    (`/events/3/customer`)."""
