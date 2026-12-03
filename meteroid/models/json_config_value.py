# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class JsonConfigValue(BaseModel):
    """A structured (JSON) config value — the "metadata" case, several fields in one entitlement."""

    kind: t.Literal["JSON"] = "JSON"

    value: t.Any


class JsonConfigValueParam(t.TypedDict):
    """The JSON of :class:`JsonConfigValue` as a dict, keyed by its JSON names: methods take either."""

    kind: t.Literal["JSON"]

    value: t.Any
