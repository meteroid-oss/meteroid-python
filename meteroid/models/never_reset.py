# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class NeverReset(BaseModel):
    """A lifetime cap: the usage never starts again."""

    type: t.Literal["never"] = "never"
    """`never`: names this variant of `Reset`."""


class NeverResetParam(t.TypedDict):
    """The JSON of :class:`NeverReset` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["never"]
    """`never`: names this variant of `Reset`."""
