# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PhaseSeatFloor(BaseModel):
    """The least seats of a managed quantity the phase bills, over every charge counting it."""

    managed_quantity: str
    """The managed quantity, by its id or its code; responses name it by code."""

    seats: Decimal
    """The least count billed, a whole decimal string."""


class PhaseSeatFloorParam(t.TypedDict):
    """The JSON of :class:`PhaseSeatFloor` as a dict, keyed by its JSON names: methods take either."""

    managed_quantity: str
    """The managed quantity, by its id or its code; responses name it by code."""

    seats: Decimal
    """The least count billed, a whole decimal string."""
