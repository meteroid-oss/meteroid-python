# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .price_component_id import PriceComponentId
    from .price_entry import PriceEntry, PriceEntryParam


@dataclasses.dataclass(kw_only=True)
class ComponentOverride(BaseModel):
    """The `ComponentOverride` object."""

    component_id: PriceComponentId

    name: str

    price_entry: PriceEntry | PriceEntryParam


class ComponentOverrideParam(t.TypedDict):
    """The JSON of :class:`ComponentOverride` as a dict, keyed by its JSON names: methods take either."""

    component_id: PriceComponentId

    name: str

    price_entry: PriceEntry | PriceEntryParam
