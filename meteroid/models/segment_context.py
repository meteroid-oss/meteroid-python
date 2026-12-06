# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class SegmentContext(BaseModel):
    """The context of a Segment event: what Meteroid reads of it."""

    _JSON_KEYS: t.ClassVar[t.Mapping[str, str]] = {
        "group_id": "groupId",
    }

    group_id: str | None | Unset = UNSET
    """The group (account) the event is for: the customer's alias by default."""


class SegmentContextParam(t.TypedDict, total=False):
    """The JSON of :class:`SegmentContext` as a dict, keyed by its JSON names: methods take either."""

    groupId: str | None
    """The group (account) the event is for: the customer's alias by default."""
