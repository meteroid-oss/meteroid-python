# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class Invoicing(BaseModel):
    """How the subscription is invoiced."""

    auto_finalize: bool
    """Invoices are finalized and sent without a review."""

    charge_automatically: bool
    """Invoices are charged to the customer's payment method."""

    net_terms: int
    """Days an invoice is due after it is issued."""

    memo: str | None = None
    """Printed on every invoice."""

    purchase_order: str | None = None
    """The customer's purchase order number, printed on every invoice."""
