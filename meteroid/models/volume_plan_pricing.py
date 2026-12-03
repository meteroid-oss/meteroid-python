# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .tier_row import TierRow, TierRowParam


@dataclasses.dataclass(kw_only=True)
class VolumePlanPricing(BaseModel):
    """The `VolumePlanPricing` object."""

    tiers: list[TierRow]

    type: t.Literal["VOLUME"] = "VOLUME"

    block_size: int | None = None


class _VolumePlanPricingParamRequired(t.TypedDict):
    tiers: t.Sequence[TierRow | TierRowParam]

    type: t.Literal["VOLUME"]


class VolumePlanPricingParam(_VolumePlanPricingParamRequired, total=False):
    """The JSON of :class:`VolumePlanPricing` as a dict, keyed by its JSON names: methods take either."""

    block_size: int | None
