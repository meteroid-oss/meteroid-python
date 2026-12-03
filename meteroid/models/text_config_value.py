# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class TextConfigValue(BaseModel):
    """A text config value."""

    kind: t.Literal["TEXT"] = "TEXT"

    value: str


class TextConfigValueParam(t.TypedDict):
    """The JSON of :class:`TextConfigValue` as a dict, keyed by its JSON names: methods take either."""

    kind: t.Literal["TEXT"]

    value: str
