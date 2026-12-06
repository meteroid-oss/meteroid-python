# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .filter_op import FilterOp, FilterOpLiteral


@dataclasses.dataclass(kw_only=True)
class Filter(BaseModel):
    """Only the events whose `property` matches count. Filters are ANDed; a negation (`not_equal`,
    `not_in`) leaves out an event without the property."""

    op: FilterOp

    property: str
    """The event property compared, not blank."""

    values: list[str]
    """The values compared with, one at least."""


class FilterParam(t.TypedDict):
    """The JSON of :class:`Filter` as a dict, keyed by its JSON names: methods take either."""

    op: FilterOp | FilterOpLiteral | str

    property: str
    """The event property compared, not blank."""

    values: list[str]
    """The values compared with, one at least."""
