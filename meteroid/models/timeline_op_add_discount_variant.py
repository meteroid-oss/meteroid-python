# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class TimelineOpAddDiscountVariant(BaseModel):
    """A percentage off one of the subscription's charges for a window."""

    charge: str

    end_date: date
    """Exclusive."""

    percent: Decimal
    """Above 0, at most 100: `"20"` is 20%."""

    start_date: date

    type: t.Literal["add_discount"] = "add_discount"

    label: str | None | Unset = UNSET

    prorated: bool | None = None

    reason: str | None | Unset = UNSET


class _TimelineOpAddDiscountVariantParamRequired(t.TypedDict):
    charge: str

    end_date: date
    """Exclusive."""

    percent: Decimal
    """Above 0, at most 100: `"20"` is 20%."""

    start_date: date

    type: t.Literal["add_discount"]


class TimelineOpAddDiscountVariantParam(
    _TimelineOpAddDiscountVariantParamRequired, total=False
):
    """The JSON of :class:`TimelineOpAddDiscountVariant` as a dict, keyed by its JSON names: methods take either."""

    label: str | None

    prorated: bool

    reason: str | None
