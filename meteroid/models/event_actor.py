# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .event_actor_type import EventActorType


@dataclasses.dataclass(kw_only=True)
class EventActor(BaseModel):
    """Who made the change an event tells of."""

    type: EventActorType

    id: str | None = None
    """Its prefixed id; absent for `system`."""
