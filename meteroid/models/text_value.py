# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class TextValue(BaseModel):
    """A text, or one of a select's options."""

    text: str

    type: t.Literal["text"] = "text"
    """`text`: names this variant of `EntitlementValue`."""


class TextValueParam(t.TypedDict):
    """The JSON of :class:`TextValue` as a dict, keyed by its JSON names: methods take either."""

    text: str

    type: t.Literal["text"]
    """`text`: names this variant of `EntitlementValue`."""
