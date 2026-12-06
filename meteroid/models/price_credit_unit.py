# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PriceCreditUnit(BaseModel):
    """A usage or overage price expressed in a credit unit: its amounts are credits, each worth
    `rate` of the price currency when billed."""

    rate: Decimal
    """What one credit is worth when billed, a decimal string in the price currency's major
    unit; not negative."""

    unit: str
    """The credit unit the price's amounts are in, by code or id; responses name it by code."""


class PriceCreditUnitParam(t.TypedDict):
    """The JSON of :class:`PriceCreditUnit` as a dict, keyed by its JSON names: methods take either."""

    rate: Decimal
    """What one credit is worth when billed, a decimal string in the price currency's major
    unit; not negative."""

    unit: str
    """The credit unit the price's amounts are in, by code or id; responses name it by code."""
