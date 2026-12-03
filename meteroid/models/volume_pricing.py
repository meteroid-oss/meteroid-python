# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .tier_row import TierRow, TierRowParam


@dataclasses.dataclass(kw_only=True)
class VolumePricing(BaseModel):
    """The `VolumePricing` object."""

    tiers: list[TierRow]

    type: t.Literal["VOLUME"] = "VOLUME"

    block_size: int | None = None


class _VolumePricingParamRequired(t.TypedDict):
    tiers: t.Sequence[TierRow | TierRowParam]

    type: t.Literal["VOLUME"]


class VolumePricingParam(_VolumePricingParamRequired, total=False):
    """The JSON of :class:`VolumePricing` as a dict, keyed by its JSON names: methods take either."""

    block_size: int | None
