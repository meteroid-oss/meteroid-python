# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class DynamicModel(BaseModel):
    """The amount the metric sums, in major units of the price currency (12.34, not 1234), billed
    as is: each event carries its own price."""

    type: t.Literal["dynamic"] = "dynamic"
    """`dynamic`: names this variant of `PriceModel`."""


class DynamicModelParam(t.TypedDict):
    """The JSON of :class:`DynamicModel` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["dynamic"]
    """`dynamic`: names this variant of `PriceModel`."""
