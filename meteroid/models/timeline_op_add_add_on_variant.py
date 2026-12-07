# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .add_on_end_input import AddOnEndInput, AddOnEndInputParam


@dataclasses.dataclass(kw_only=True)
class TimelineOpAddAddOnVariant(BaseModel):
    """An add-on for a window, or one of the subscription's given an end."""

    add_on: str
    """By its id or its code."""

    end_date: date
    """Exclusive."""

    start_date: date

    type: t.Literal["add_add_on"] = "add_add_on"

    at_end: AddOnEndInput | AddOnEndInputParam | None = None
    """`remove` when left out."""

    free: bool | None = None

    label: str | None | Unset = UNSET

    prorated: bool | None = None

    quantity: int | None = None

    reason: str | None | Unset = UNSET

    subscription_add_on: str | None | Unset = UNSET
    """One of the subscription's add-ons to end at `end_date`, instead of a new one."""


class _TimelineOpAddAddOnVariantParamRequired(t.TypedDict):
    add_on: str
    """By its id or its code."""

    end_date: date
    """Exclusive."""

    start_date: date

    type: t.Literal["add_add_on"]


class TimelineOpAddAddOnVariantParam(
    _TimelineOpAddAddOnVariantParamRequired, total=False
):
    """The JSON of :class:`TimelineOpAddAddOnVariant` as a dict, keyed by its JSON names: methods take either."""

    at_end: AddOnEndInput | AddOnEndInputParam
    """`remove` when left out."""

    free: bool

    label: str | None

    prorated: bool

    quantity: int

    reason: str | None

    subscription_add_on: str | None
    """One of the subscription's add-ons to end at `end_date`, instead of a new one."""
