# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .line_billing import LineBilling
    from .line_credits import LineCredits
    from .line_kind import LineKind
    from .product_ref import ProductRef
    from .sub_line import SubLine


@dataclasses.dataclass(kw_only=True)
class DocumentLine(BaseModel):
    """A line of a document, as it was billed."""

    amount: int
    """In minor units, before discounts and tax."""

    end_date: date
    """The day after the last it bills: the period is `[start_date, end_date)`."""

    id: str
    """Its id within its document: a credit note names the invoice lines it credits by it, and a
    draft's edit the lines it keeps. A preview's lines have ids of their own, never issued."""

    kind: LineKind
    """What the line bills."""

    name: str
    """As printed: the charge's name, or the name a line written by hand was given."""

    prorated: bool
    """Billed for part of its period only (a change mid-period, a first period started late)."""

    start_date: date
    """The first day the line bills."""

    tax: int
    """The tax on `taxable_amount`, in minor units."""

    tax_rate: Decimal
    """A percentage as a decimal string: `"20"` is 20%."""

    taxable_amount: int
    """What is taxed of `amount`, discounts and promotional credit taken off."""

    total: int
    """`taxable_amount + tax`."""

    billing: LineBilling | None = None
    """How the charge it bills recurs; absent on a line written by hand."""

    credits: LineCredits | None = None
    """The credit unit its usage is priced in, and what the customer's credits covered."""

    description: str | None = None
    """Printed under its name; absent when blank."""

    dimensions: dict[str, str] | None = None
    """The values of the dimensions a usage line is grouped by."""

    list_unit_price: Decimal | None = None
    """What one unit costs for a whole period, in the currency's major unit: `unit_price` on a
    line billed whole; absent on a prorated line whose units are not all priced alike."""

    product: ProductRef | None = None
    """The product billed; absent on a line written by hand."""

    quantity: Decimal | None = None
    """Absent on a line its `sub_lines` add up (tiers, packages, dimension rates)."""

    sub_lines: list[SubLine] | None = None
    """Tiers, packages or dimension rates the line adds up."""

    unit_price: Decimal | None = None
    """What each unit bills, in the currency's major unit: on a prorated line, `amount` over
    `quantity`. Absent as `quantity` is."""

    unit_price_is_rate: bool | None = None
    """`unit_price` is a rate of `quantity`, an amount of money: `0.029` bills 2.9% of it.
    Present on such a line only."""
