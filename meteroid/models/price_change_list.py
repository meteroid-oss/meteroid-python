# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .price_change import PriceChange


@dataclasses.dataclass(kw_only=True)
class PriceChangeList(BaseModel):
    """The price changes rollouts wrote on a subscription, still ahead, by date."""

    data: list[PriceChange]
