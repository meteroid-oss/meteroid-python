# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RemainingTermFee(BaseModel):
    """An early-termination fee of a share of the fixed fees left to the term's end."""

    percent: Decimal
    """0 to 100."""

    type: t.Literal["percent_of_remaining"] = "percent_of_remaining"
    """`percent_of_remaining`: names this variant of `TerminationFee`."""


class RemainingTermFeeParam(t.TypedDict):
    """The JSON of :class:`RemainingTermFee` as a dict, keyed by its JSON names: methods take either."""

    percent: Decimal
    """0 to 100."""

    type: t.Literal["percent_of_remaining"]
    """`percent_of_remaining`: names this variant of `TerminationFee`."""
