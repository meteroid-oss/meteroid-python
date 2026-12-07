# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class UpdateCreditUnit(BaseModel):
    """A merge patch: a field left out is unchanged, `null` clears it. In `prices`, a currency set
    replaces its price (the previous one is kept for what pinned it) and `null` stops selling the
    unit in that currency; currencies left out keep theirs."""

    name: str | None | Unset = UNSET

    plural_name: str | None | Unset = UNSET

    prices: dict[str, Decimal | None] | None | Unset = UNSET
    """The prices to set, by currency; `null` archives a currency's price."""

    product: str | None | Unset = UNSET
    """The product its sales are booked under, by code or id; `null`: the unit is no longer sold."""

    symbol: str | None | Unset = UNSET


class UpdateCreditUnitParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateCreditUnit` as a dict, keyed by its JSON names: methods take either."""

    name: str | None

    plural_name: str | None

    prices: dict[str, Decimal | None] | None
    """The prices to set, by currency; `null` archives a currency's price."""

    product: str | None
    """The product its sales are booked under, by code or id; `null`: the unit is no longer sold."""

    symbol: str | None
