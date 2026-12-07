# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CostInput(BaseModel):
    """What a credit grant costs the customer, net of tax."""

    amount: int
    """In minor units of `currency`; zero or more."""

    currency: str
    """The currency it was paid in (ISO 4217)."""


class CostInputParam(t.TypedDict):
    """The JSON of :class:`CostInput` as a dict, keyed by its JSON names: methods take either."""

    amount: int
    """In minor units of `currency`; zero or more."""

    currency: str
    """The currency it was paid in (ISO 4217)."""
