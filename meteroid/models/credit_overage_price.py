# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CreditOveragePrice(BaseModel):
    """The overage price per credit in one currency: the usage charges' own, else the credit
    unit's value there."""

    currency: str

    varies: bool
    """The usage charges priced in the unit bill different prices."""

    price: Decimal | None = None
    """Absent when none applies (credits past zero are then billed at nothing), or when it
    varies."""


class _CreditOveragePriceParamRequired(t.TypedDict):
    currency: str

    varies: bool
    """The usage charges priced in the unit bill different prices."""


class CreditOveragePriceParam(_CreditOveragePriceParamRequired, total=False):
    """The JSON of :class:`CreditOveragePrice` as a dict, keyed by its JSON names: methods take either."""

    price: Decimal | None
    """Absent when none applies (credits past zero are then billed at nothing), or when it
    varies."""
