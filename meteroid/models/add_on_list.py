# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on import AddOn


@dataclasses.dataclass(kw_only=True)
class AddOnList(BaseModel):
    """A page of `AddOn` items, by cursor: pass `next_cursor` as `after` for the next."""

    data: list[AddOn]
    """The items of the page, in the list's order."""

    has_more: bool
    """Whether another page follows: `next_cursor` is set when it does."""

    next_cursor: str | None
    """Pass it as `after` for the next page; null on the last."""
