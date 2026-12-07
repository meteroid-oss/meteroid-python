# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class OnValue(BaseModel):
    """A boolean feature switched on."""

    type: t.Literal["on"] = "on"
    """`on`: names this variant of `EntitlementValue`."""


class OnValueParam(t.TypedDict):
    """The JSON of :class:`OnValue` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["on"]
    """`on`: names this variant of `EntitlementValue`."""
