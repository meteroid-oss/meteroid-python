# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class InvoicesDuration(BaseModel):
    """A subscription's first invoices: how coupons made before durations in months last. Read only."""

    invoices: int
    """How many invoices it discounts."""

    type: t.Literal["invoices"] = "invoices"
    """`invoices`: names this variant of `Duration`."""
