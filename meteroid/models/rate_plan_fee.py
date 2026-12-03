# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .term_rate import TermRate, TermRateParam


@dataclasses.dataclass(kw_only=True)
class RatePlanFee(BaseModel):
    """Recurring rate fee (e.g., monthly subscription)"""

    rates: list[TermRate]

    type: t.Literal["RATE"] = "RATE"


class RatePlanFeeParam(t.TypedDict):
    """The JSON of :class:`RatePlanFee` as a dict, keyed by its JSON names: methods take either."""

    rates: t.Sequence[TermRate | TermRateParam]

    type: t.Literal["RATE"]
