# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .tax_exemption import TaxExemption


@dataclasses.dataclass(kw_only=True)
class DocumentTax(BaseModel):
    """One rate of the document's tax."""

    amount: int
    """The tax at this rate, in minor units: negative on a credit note."""

    name: str
    """As printed (`VAT 20%`)."""

    rate: Decimal
    """A percentage as a decimal string: `"20"` is 20%."""

    taxable_amount: int
    """What the rate applies to, in minor units: negative on a credit note, and where credit or
    proration lines net below zero."""

    exemption: TaxExemption | None = None
    """Why the rate is 0; absent on a tax applied."""

    exemption_reason: str | None = None
    """The legal mention of the exemption."""

    reference: str | None = None
    """The rate's accounting code."""
