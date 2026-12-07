# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .address import Address
    from .customer_id import CustomerId


@dataclasses.dataclass(kw_only=True)
class DocumentCustomer(BaseModel):
    """The customer a document is addressed to, as printed: as issued, or the live customer on a
    draft. The customer itself is the document's `customer`."""

    id: CustomerId
    """The customer's id."""

    name: str
    """A company's name, or a person's full name."""

    billing_address: Address | None = None
    """As the customer's own reads."""

    email: str | None = None
    """The billing email."""

    external_id: str | None = None
    """The integrator's own id of the customer, which requests may name it by."""

    vat_number: str | None = None
    """The VAT number printed."""
