# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class OffValue(BaseModel):
    """Not entitled: a boolean switched off, or a limit not granted at all."""

    type: t.Literal["off"] = "off"
    """`off`: names this variant of `EntitlementValue`."""


class OffValueParam(t.TypedDict):
    """The JSON of :class:`OffValue` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["off"]
    """`off`: names this variant of `EntitlementValue`."""
