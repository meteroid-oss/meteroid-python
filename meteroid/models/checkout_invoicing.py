# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CheckoutInvoicing(BaseModel):
    """The invoicing terms of the subscription the checkout creates."""

    auto_finalize: bool
    """Invoices are finalized and sent without a review."""

    charge_automatically: bool
    """Invoices are charged to the customer's payment method."""

    memo: str | None = None
    """Printed on every invoice."""

    net_terms: int | None = None
    """The plan's when absent."""

    purchase_order: str | None = None
    """The customer's purchase order number, printed on every invoice."""
