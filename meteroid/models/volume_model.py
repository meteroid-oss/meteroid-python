# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .tier import Tier, TierParam


@dataclasses.dataclass(kw_only=True)
class VolumeModel(BaseModel):
    """Every unit priced by the tier the total reaches."""

    tiers: list[Tier]
    """1 to 100 tiers, the first starting at unit 0, ascending."""

    type: t.Literal["volume"] = "volume"
    """`volume`: names this variant of `PriceModel`."""


class VolumeModelParam(t.TypedDict):
    """The JSON of :class:`VolumeModel` as a dict, keyed by its JSON names: methods take either."""

    tiers: t.Sequence[Tier | TierParam]
    """1 to 100 tiers, the first starting at unit 0, ascending."""

    type: t.Literal["volume"]
    """`volume`: names this variant of `PriceModel`."""
