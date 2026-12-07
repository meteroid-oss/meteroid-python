# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .timeline_op import TimelineOp, TimelineOpParam


@dataclasses.dataclass(kw_only=True)
class TimelineEdit(BaseModel):
    """The `TimelineEdit` object."""

    ops: t.Sequence[TimelineOp | TimelineOpParam]

    months: int | None | Unset = UNSET
    """How far the projection of a preview reads, 1 to 60 months; 12 by default."""


class _TimelineEditParamRequired(t.TypedDict):
    ops: t.Sequence[TimelineOp | TimelineOpParam]


class TimelineEditParam(_TimelineEditParamRequired, total=False):
    """The JSON of :class:`TimelineEdit` as a dict, keyed by its JSON names: methods take either."""

    months: int | None
    """How far the projection of a preview reads, 1 to 60 months; 12 by default."""
