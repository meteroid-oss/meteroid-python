# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class JsonValue(BaseModel):
    """Any JSON value."""

    json: t.Any
    """The value, any JSON."""

    type: t.Literal["json"] = "json"
    """`json`: names this variant of `EntitlementValue`."""


class JsonValueParam(t.TypedDict):
    """The JSON of :class:`JsonValue` as a dict, keyed by its JSON names: methods take either."""

    json: t.Any
    """The value, any JSON."""

    type: t.Literal["json"]
    """`json`: names this variant of `EntitlementValue`."""
