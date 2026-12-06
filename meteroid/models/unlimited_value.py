# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class UnlimitedValue(BaseModel):
    """A limit without bound."""

    type: t.Literal["unlimited"] = "unlimited"
    """`unlimited`: names this variant of `EntitlementValue`."""


class UnlimitedValueParam(t.TypedDict):
    """The JSON of :class:`UnlimitedValue` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["unlimited"]
    """`unlimited`: names this variant of `EntitlementValue`."""
