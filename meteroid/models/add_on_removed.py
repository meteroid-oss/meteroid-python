# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AddOnRemoved(BaseModel):
    """The add-on is removed."""

    type: t.Literal["remove"] = "remove"
    """`remove`: names this variant of `AddOnEnd`."""


class AddOnRemovedParam(t.TypedDict):
    """The JSON of :class:`AddOnRemoved` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["remove"]
    """`remove`: names this variant of `AddOnEnd`."""
