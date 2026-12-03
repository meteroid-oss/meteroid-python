# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .invoice_line_credit_unit import InvoiceLineCreditUnit
    from .invoice_line_usage_breakdown import InvoiceLineUsageBreakdown
    from .sub_line_item import SubLineItem


@dataclasses.dataclass(kw_only=True)
class InvoiceLineItem(BaseModel):
    """The `InvoiceLineItem` object."""

    amount_total: int

    end_date: date

    name: str

    start_date: date

    sub_line_items: list[SubLineItem]

    tax_rate: Decimal

    credit_unit: InvoiceLineCreditUnit | None = None
    """Usage priced in a credit unit. The line's money amounts then only carry the credits the
    customer's balance in that unit did not cover, billed at `rate`."""

    description: str | None = None

    quantity: Decimal | None = None
    """Absent on a line whose sub-lines carry its quantities."""

    quoted_unit_price: Decimal | None = None
    """The tax-included unit price the customer was quoted, on a line billed from
    tax-inclusive prices. `unit_price` is its net counterpart."""

    unit_price: Decimal | None = None
    """Absent on a line whose sub-lines carry its prices."""

    usage_breakdown: InvoiceLineUsageBreakdown | None = None
    """The line broken down by its metric's `usage_breakdown_key`: each value's quantity and its
    part of the line's amount. Together they add up to the line's quantity and amount."""
