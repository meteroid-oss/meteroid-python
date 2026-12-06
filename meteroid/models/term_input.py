# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .term_cancellation import TermCancellation, TermCancellationParam


@dataclasses.dataclass(kw_only=True)
class TermInput(BaseModel):
    """The `TermInput` object."""

    auto_renew: bool

    term_end: date
    """A renewal after today."""

    cancellation: TermCancellation | TermCancellationParam | None | Unset = UNSET
    """When it may be cancelled before the term ends; the term's own when left out. A lock-in
    or an early-termination fee other than the term's needs full contract terms."""

    notice_days: int | None = None
    """Days before the term's end an opt-out is still taken, at most 366."""

    renewal_months: int | None = None
    """Each renewal's length."""

    uplift_percent: Decimal | None | Unset = UNSET
    """Prices raised by this percentage at each renewal."""


class _TermInputParamRequired(t.TypedDict):
    auto_renew: bool

    term_end: date
    """A renewal after today."""


class TermInputParam(_TermInputParamRequired, total=False):
    """The JSON of :class:`TermInput` as a dict, keyed by its JSON names: methods take either."""

    cancellation: TermCancellation | TermCancellationParam | None
    """When it may be cancelled before the term ends; the term's own when left out. A lock-in
    or an early-termination fee other than the term's needs full contract terms."""

    notice_days: int
    """Days before the term's end an opt-out is still taken, at most 366."""

    renewal_months: int
    """Each renewal's length."""

    uplift_percent: Decimal | None
    """Prices raised by this percentage at each renewal."""
