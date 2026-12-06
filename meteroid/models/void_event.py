# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class VoidEvent(BaseModel):
    """The event to void, by its customer."""

    customer: str
    """The event's customer: its Meteroid id or its external id."""


class VoidEventParam(t.TypedDict):
    """The JSON of :class:`VoidEvent` as a dict, keyed by its JSON names: methods take either."""

    customer: str
    """The event's customer: its Meteroid id or its external id."""
