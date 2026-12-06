# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .term_cancellation import TermCancellation, TermCancellationParam


@dataclasses.dataclass(kw_only=True)
class QuoteTerm(BaseModel):
    """The contract term the quote signs (Enterprise): its subscription ends `term_months` after its
    start, and renews by `renewal_months` when `auto_renew`."""

    term_months: int
    """1 to 120, a whole number of every period its charges bill on."""

    auto_renew: bool | None = None
    """True when left out."""

    cancellation: TermCancellation | None = None
    """When it may be cancelled before its term ends; `anytime` when left out."""

    notice_days: int | None = None
    """Days before a term's end an opt-out is still accepted, fewer than the term lasts
    (28 days a month of `term_months`); 0 when left out."""

    renewal_months: int | None = None
    """Each renewal's length, 1 to 120; `term_months` when left out."""

    uplift_percent: Decimal | None = None
    """The price rise at each renewal, in percent."""


class _QuoteTermParamRequired(t.TypedDict):
    term_months: int
    """1 to 120, a whole number of every period its charges bill on."""


class QuoteTermParam(_QuoteTermParamRequired, total=False):
    """The JSON of :class:`QuoteTerm` as a dict, keyed by its JSON names: methods take either."""

    auto_renew: bool
    """True when left out."""

    cancellation: TermCancellation | TermCancellationParam
    """When it may be cancelled before its term ends; `anytime` when left out."""

    notice_days: int
    """Days before a term's end an opt-out is still accepted, fewer than the term lasts
    (28 days a month of `term_months`); 0 when left out."""

    renewal_months: int
    """Each renewal's length, 1 to 120; `term_months` when left out."""

    uplift_percent: Decimal
    """The price rise at each renewal, in percent."""
