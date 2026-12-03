# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class FixedDiscount(BaseModel):
    """The `FixedDiscount` object."""

    amount: str

    currency: str

    type: t.Literal["FIXED"] = "FIXED"


class FixedDiscountParam(t.TypedDict):
    """The JSON of :class:`FixedDiscount` as a dict, keyed by its JSON names: methods take either."""

    amount: str

    currency: str

    type: t.Literal["FIXED"]
