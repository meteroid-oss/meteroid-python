# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class ExtendTrial(BaseModel):
    """A trial's new end, later than its current one: a day, or days added to its end. One of the two."""

    days: int | None | Unset = UNSET
    """Days added to the current end, at least one."""

    end_date: date | None | Unset = UNSET
    """The new end, exclusive."""


class ExtendTrialParam(t.TypedDict, total=False):
    """The JSON of :class:`ExtendTrial` as a dict, keyed by its JSON names: methods take either."""

    days: int | None
    """Days added to the current end, at least one."""

    end_date: date | None
    """The new end, exclusive."""
