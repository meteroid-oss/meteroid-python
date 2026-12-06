# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .termination_fee import TerminationFee, TerminationFeeParam


@dataclasses.dataclass(kw_only=True)
class CancellableWithFee(BaseModel):
    """Cancelled before the term's end with an early-termination fee, the period paid in advance
    kept."""

    fee: TerminationFee

    type: t.Literal["with_fee"] = "with_fee"
    """`with_fee`: names this variant of `TermCancellation`."""


class CancellableWithFeeParam(t.TypedDict):
    """The JSON of :class:`CancellableWithFee` as a dict, keyed by its JSON names: methods take either."""

    fee: TerminationFee | TerminationFeeParam

    type: t.Literal["with_fee"]
    """`with_fee`: names this variant of `TermCancellation`."""
