# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class RateInput(BaseModel):
    """A key's rate to set from the batch's day."""

    key: list[str]
    """A pattern per dimension, in the card's order: a value, a prefix ending in `*`, or `*`."""

    rate: Decimal
    """Per `unit_size` units, a decimal string: in the currency's major unit on a money card, in
    credit units on a credit unit card."""

    currency: str | None | Unset = UNSET
    """Required on a money card, left out on a credit unit card."""

    label: str | None | Unset = UNSET
    """A free-text name of the key."""


class _RateInputParamRequired(t.TypedDict):
    key: list[str]
    """A pattern per dimension, in the card's order: a value, a prefix ending in `*`, or `*`."""

    rate: Decimal
    """Per `unit_size` units, a decimal string: in the currency's major unit on a money card, in
    credit units on a credit unit card."""


class RateInputParam(_RateInputParamRequired, total=False):
    """The JSON of :class:`RateInput` as a dict, keyed by its JSON names: methods take either."""

    currency: str | None
    """Required on a money card, left out on a credit unit card."""

    label: str | None
    """A free-text name of the key."""
