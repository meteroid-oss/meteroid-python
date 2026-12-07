# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class FixedTerminationFee(BaseModel):
    """A fixed early-termination fee."""

    amount: int
    """In minor units of the subscription's currency, 0 or more."""

    type: t.Literal["fixed"] = "fixed"
    """`fixed`: names this variant of `TerminationFee`."""


class FixedTerminationFeeParam(t.TypedDict):
    """The JSON of :class:`FixedTerminationFee` as a dict, keyed by its JSON names: methods take either."""

    amount: int
    """In minor units of the subscription's currency, 0 or more."""

    type: t.Literal["fixed"]
    """`fixed`: names this variant of `TerminationFee`."""
