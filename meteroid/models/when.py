# this file is @generated
from __future__ import annotations

import dataclasses
import datetime as _datetime
import typing as t
from datetime import date

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .when_type import WhenType, WhenTypeLiteral


@dataclasses.dataclass(kw_only=True)
class When(BaseModel):
    """When a change takes effect: a plan change, an amendment or a level move now or at the period's
    end, a downgrade of plan or level at the period's end only; a cancellation also on a date. A
    `when` the change cannot take is refused (`422 when_refused`)."""

    type: WhenType | WhenTypeLiteral | str
    """When it takes effect."""

    date: _datetime.date | None | Unset = UNSET
    """The day it takes effect, with `type: date` only (required then)."""


class _WhenParamRequired(t.TypedDict):
    type: WhenType | WhenTypeLiteral | str


class _WhenParamOptional(t.TypedDict, total=False):
    date: date | None


class WhenParam(_WhenParamRequired, _WhenParamOptional):
    """The JSON of :class:`When` as a dict, keyed by its JSON names: methods take either."""
