# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CreateCreditUnit(BaseModel):
    """A credit unit to create, with its product and prices."""

    code: str
    """4 to 64 characters A-Z, 0-9 or `_`, starting with a letter (upper-cased); immutable."""

    name: str
    """What one unit is called ("Credit"), at most 64 characters."""

    plural_name: str
    """What several units are called ("Credits"), at most 64 characters."""

    precision: int
    """Decimal places of an amount in the unit, 0 to 6; immutable."""

    prices: dict[str, Decimal] | None = None
    """The price of one unit per currency (`{"EUR": "0.01"}`)."""

    product: str | None | Unset = UNSET
    """The product its sales are booked under, by code or id; without one, top-ups of the unit
    are refused until it is set."""

    symbol: str | None | Unset = UNSET
    """Printed beside amounts in the unit, at most 8 characters; blank reads as none."""


class _CreateCreditUnitParamRequired(t.TypedDict):
    code: str
    """4 to 64 characters A-Z, 0-9 or `_`, starting with a letter (upper-cased); immutable."""

    name: str
    """What one unit is called ("Credit"), at most 64 characters."""

    plural_name: str
    """What several units are called ("Credits"), at most 64 characters."""

    precision: int
    """Decimal places of an amount in the unit, 0 to 6; immutable."""


class CreateCreditUnitParam(_CreateCreditUnitParamRequired, total=False):
    """The JSON of :class:`CreateCreditUnit` as a dict, keyed by its JSON names: methods take either."""

    prices: dict[str, Decimal]
    """The price of one unit per currency (`{"EUR": "0.01"}`)."""

    product: str | None
    """The product its sales are booked under, by code or id; without one, top-ups of the unit
    are refused until it is set."""

    symbol: str | None
    """Printed beside amounts in the unit, at most 8 characters; blank reads as none."""
