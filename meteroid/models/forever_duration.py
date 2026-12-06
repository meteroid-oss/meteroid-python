# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ForeverDuration(BaseModel):
    """For as long as the subscription runs."""

    type: t.Literal["forever"] = "forever"
    """`forever`: names this variant of `Duration`."""


class ForeverDurationParam(t.TypedDict):
    """The JSON of :class:`ForeverDuration` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["forever"]
    """`forever`: names this variant of `Duration`."""
