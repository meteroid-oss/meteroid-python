# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class LegacyModel(BaseModel):
    """A price v2's model cannot express (written through API v1 or the dashboard): read only, so a
    read never fails, and refused on a write. Read it in full with API v1."""

    reason: str
    """What v2 cannot express of it."""

    type: t.Literal["legacy"] = "legacy"
    """`legacy`: names this variant of `PriceModel`."""


class LegacyModelParam(t.TypedDict):
    """The JSON of :class:`LegacyModel` as a dict, keyed by its JSON names: methods take either."""

    reason: str
    """What v2 cannot express of it."""

    type: t.Literal["legacy"]
    """`legacy`: names this variant of `PriceModel`."""
