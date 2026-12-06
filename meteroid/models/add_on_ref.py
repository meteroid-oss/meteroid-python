# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_id import AddOnId


@dataclasses.dataclass(kw_only=True)
class AddOnRef(BaseModel):
    """A add-on named by another resource."""

    code: str
    """Its code; its id when the code cannot be read."""

    id: AddOnId
    """Its id."""


class AddOnRefParam(t.TypedDict):
    """The JSON of :class:`AddOnRef` as a dict, keyed by its JSON names: methods take either."""

    code: str
    """Its code; its id when the code cannot be read."""

    id: AddOnId
    """Its id."""
