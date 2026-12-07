# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class MeteredQuantity(BaseModel):
    """Usage measured by a metric."""

    metric: str
    """The metric, by code or id."""

    type: t.Literal["metered"] = "metered"
    """`metered`: names this variant of `Quantity`."""


class MeteredQuantityParam(t.TypedDict):
    """The JSON of :class:`MeteredQuantity` as a dict, keyed by its JSON names: methods take either."""

    metric: str
    """The metric, by code or id."""

    type: t.Literal["metered"]
    """`metered`: names this variant of `Quantity`."""
