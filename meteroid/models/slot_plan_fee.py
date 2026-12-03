# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .term_rate import TermRate, TermRateParam


@dataclasses.dataclass(kw_only=True)
class SlotPlanFee(BaseModel):
    """Slot-based fee (e.g., per-seat pricing)"""

    rates: list[TermRate]

    slot_unit_name: str

    type: t.Literal["SLOT"] = "SLOT"

    minimum_count: int | None = None

    quota: int | None = None


class _SlotPlanFeeParamRequired(t.TypedDict):
    rates: t.Sequence[TermRate | TermRateParam]

    slot_unit_name: str

    type: t.Literal["SLOT"]


class SlotPlanFeeParam(_SlotPlanFeeParamRequired, total=False):
    """The JSON of :class:`SlotPlanFee` as a dict, keyed by its JSON names: methods take either."""

    minimum_count: int | None

    quota: int | None
