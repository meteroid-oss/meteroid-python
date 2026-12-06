# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class InvoicePaymentLink(BaseModel):
    """A link to an invoice's hosted payment page."""

    url: str
    """The page the customer pays the invoice on, by the means its invoicing entity's providers
    offer. It carries a token: whoever holds it reads and pays this invoice, so send it to the
    customer only. It works until 30 days past the due date (120 days past the issue at most,
    10 days from now at least); asked again meanwhile, the same link may be given."""
