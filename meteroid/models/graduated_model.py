# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .tier import Tier, TierParam


@dataclasses.dataclass(kw_only=True)
class GraduatedModel(BaseModel):
    """Each unit priced by the tier it falls in."""

    tiers: list[Tier]
    """1 to 100 tiers, the first starting at unit 0, ascending."""

    type: t.Literal["graduated"] = "graduated"
    """`graduated`: names this variant of `PriceModel`."""


class GraduatedModelParam(t.TypedDict):
    """The JSON of :class:`GraduatedModel` as a dict, keyed by its JSON names: methods take either."""

    tiers: t.Sequence[Tier | TierParam]
    """1 to 100 tiers, the first starting at unit 0, ascending."""

    type: t.Literal["graduated"]
    """`graduated`: names this variant of `PriceModel`."""
