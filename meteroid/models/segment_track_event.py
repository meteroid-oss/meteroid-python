# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .segment_context import SegmentContext, SegmentContextParam


@dataclasses.dataclass(kw_only=True)
class SegmentTrackEvent(BaseModel):
    """A Segment `track` event; any other field Segment sends is ignored."""

    _JSON_KEYS: t.ClassVar[t.Mapping[str, str]] = {
        "group_id": "groupId",
        "message_id": "messageId",
        "user_id": "userId",
    }

    event: str
    """The event's name, as written in Segment: the event code metrics read."""

    message_id: str
    """Segment's id of the message: the event's `event_id`, so Segment's retries count once."""

    context: SegmentContext | SegmentContextParam | None | Unset = UNSET
    """Segment's context: only its `groupId` is read."""

    group_id: str | None | Unset = UNSET
    """A group id mapped to the top level, read before `context.groupId`."""

    properties: dict[str, t.Any] | None | Unset = UNSET
    """Nested objects are flattened to dotted keys (`plan.tier`), arrays kept as JSON text, nulls
    dropped."""

    timestamp: str | None | Unset = UNSET
    """RFC 3339; the time it is received when left out."""

    type: str | None | Unset = UNSET
    """`track`, when sent."""

    user_id: str | None | Unset = UNSET
    """The user: the customer's alias with `customer=user`."""


class _SegmentTrackEventParamRequired(t.TypedDict):
    event: str
    """The event's name, as written in Segment: the event code metrics read."""

    messageId: str
    """Segment's id of the message: the event's `event_id`, so Segment's retries count once."""


class SegmentTrackEventParam(_SegmentTrackEventParamRequired, total=False):
    """The JSON of :class:`SegmentTrackEvent` as a dict, keyed by its JSON names: methods take either."""

    context: SegmentContext | SegmentContextParam | None
    """Segment's context: only its `groupId` is read."""

    groupId: str | None
    """A group id mapped to the top level, read before `context.groupId`."""

    properties: dict[str, t.Any] | None
    """Nested objects are flattened to dotted keys (`plan.tier`), arrays kept as JSON text, nulls
    dropped."""

    timestamp: str | None
    """RFC 3339; the time it is received when left out."""

    type: str | None
    """`track`, when sent."""

    userId: str | None
    """The user: the customer's alias with `customer=user`."""
