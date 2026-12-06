# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PhaseMinimumAmountVariant(BaseModel):
    """This amount per period, in minor units, on `products` (by id or code; every charge when
    empty)."""

    amount: int

    type: t.Literal["amount"] = "amount"

    products: list[str] | None = None


class _PhaseMinimumAmountVariantParamRequired(t.TypedDict):
    amount: int

    type: t.Literal["amount"]


class PhaseMinimumAmountVariantParam(
    _PhaseMinimumAmountVariantParamRequired, total=False
):
    """The JSON of :class:`PhaseMinimumAmountVariant` as a dict, keyed by its JSON names: methods take either."""

    products: list[str]
