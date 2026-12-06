# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .next_invoice_change import NextInvoiceChange
    from .retention_offer_kind import RetentionOfferKind


@dataclasses.dataclass(kw_only=True)
class PresentedRetentionOffer(BaseModel):
    """What the customer is offered to stay."""

    description: str

    kind: RetentionOfferKind

    title: str

    discount_label: str | None = None
    """A coupon offer's discount, e.g. "20% off your next 3 invoices"."""

    effective_date: date | None = None
    """When the discount or the plan change would apply."""

    next_invoice: NextInvoiceChange | None = None

    plan_name: str | None = None
    """A plan change offer's target plan."""

    terms: str | None = None
    """What else the customer should know, e.g. when the regular price applies again."""
