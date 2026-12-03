# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .tier_row import TierRow, TierRowParam


@dataclasses.dataclass(kw_only=True)
class TieredPricing(BaseModel):
    """The `TieredPricing` object."""

    tiers: list[TierRow]

    type: t.Literal["TIERED"] = "TIERED"

    block_size: int | None = None


class _TieredPricingParamRequired(t.TypedDict):
    tiers: t.Sequence[TierRow | TierRowParam]

    type: t.Literal["TIERED"]


class TieredPricingParam(_TieredPricingParamRequired, total=False):
    """The JSON of :class:`TieredPricing` as a dict, keyed by its JSON names: methods take either."""

    block_size: int | None
