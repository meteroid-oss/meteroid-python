# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .term_cancellation import TermCancellation


@dataclasses.dataclass(kw_only=True)
class Term(BaseModel):
    """The contract term: where it ends and whether it renews."""

    auto_renew: bool

    cancellation: TermCancellation
    """When it may be cancelled before the term ends: `anytime`, `at_term_end` (a lock-in,
    ended earlier only with `end_term_early` on `POST …/cancel`), or `with_fee`."""

    notice_cutoff: date
    """The last day an opt-out is taken."""

    notice_days: int

    renewal_months: int

    term_end: date

    uplift_percent: Decimal | None
