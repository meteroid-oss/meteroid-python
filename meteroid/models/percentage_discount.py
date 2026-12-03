# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PercentageDiscount(BaseModel):
    """The `PercentageDiscount` object."""

    percentage: str

    type: t.Literal["PERCENTAGE"] = "PERCENTAGE"


class PercentageDiscountParam(t.TypedDict):
    """The JSON of :class:`PercentageDiscount` as a dict, keyed by its JSON names: methods take either."""

    percentage: str

    type: t.Literal["PERCENTAGE"]
