# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ScheduleRollout(BaseModel):
    """The `ScheduleRollout` object."""

    revision: int
    """The `revision` of the draft read: refused when its settings changed since."""


class ScheduleRolloutParam(t.TypedDict):
    """The JSON of :class:`ScheduleRollout` as a dict, keyed by its JSON names: methods take either."""

    revision: int
    """The `revision` of the draft read: refused when its settings changed since."""
