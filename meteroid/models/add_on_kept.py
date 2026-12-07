# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AddOnKept(BaseModel):
    """The add-on stays, paid: at `price`, else at its catalog price."""

    type: t.Literal["keep"] = "keep"
    """`keep`: names this variant of `AddOnEnd`."""

    price: Decimal | None = None
    """In the subscription's currency, its major unit; the catalog price when absent."""


class _AddOnKeptParamRequired(t.TypedDict):
    type: t.Literal["keep"]
    """`keep`: names this variant of `AddOnEnd`."""


class AddOnKeptParam(_AddOnKeptParamRequired, total=False):
    """The JSON of :class:`AddOnKept` as a dict, keyed by its JSON names: methods take either."""

    price: Decimal | None
    """In the subscription's currency, its major unit; the catalog price when absent."""
