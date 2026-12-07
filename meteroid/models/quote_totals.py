# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .contract_value import ContractValue
    from .quote_recurring_total import QuoteRecurringTotal


@dataclasses.dataclass(kw_only=True)
class QuoteTotals(BaseModel):
    """What the quote adds up to, amounts in minor units of `currency`."""

    currency: str

    recurring: list[QuoteRecurringTotal]
    """By cadence, shortest first; one-time charges last."""

    usage: bool
    """Some line bills usage, which the totals leave out."""

    contract: ContractValue | None = None

    first_invoice: int | None = None
    """The subscription's first invoice, before tax."""

    first_invoice_date: date | None = None
    """The day it is issued."""
