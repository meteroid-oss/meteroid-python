# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class NoticeWaiverInput(BaseModel):
    """An operator accepting an opt-out after the notice cutoff."""

    reason: str
    """Why the late opt-out is accepted, 1 to 500 characters."""


class NoticeWaiverInputParam(t.TypedDict):
    """The JSON of :class:`NoticeWaiverInput` as a dict, keyed by its JSON names: methods take either."""

    reason: str
    """Why the late opt-out is accepted, 1 to 500 characters."""
