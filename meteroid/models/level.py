# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class Level(BaseModel):
    """A level of a price sold in levels: a fee each period including some usage, with an overage
    rate beyond it."""

    included: Decimal
    """The usage the level includes each period, a whole decimal string."""

    overage_unit_price: Decimal
    """Per unit used beyond `included`, billed in arrears; a decimal string in the currency's
    major unit."""

    price: Decimal
    """The level's fee each period, billed in advance; a decimal string in the currency's major
    unit."""


class LevelParam(t.TypedDict):
    """The JSON of :class:`Level` as a dict, keyed by its JSON names: methods take either."""

    included: Decimal
    """The usage the level includes each period, a whole decimal string."""

    overage_unit_price: Decimal
    """Per unit used beyond `included`, billed in arrears; a decimal string in the currency's
    major unit."""

    price: Decimal
    """The level's fee each period, billed in advance; a decimal string in the currency's major
    unit."""
