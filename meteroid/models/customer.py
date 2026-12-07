# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .acquisition import Acquisition
    from .address import Address
    from .customer_id import CustomerId
    from .customer_invoicing import CustomerInvoicing
    from .customer_kind import CustomerKind
    from .customer_tax import CustomerTax
    from .shipping_address import ShippingAddress


@dataclasses.dataclass(kw_only=True)
class Customer(BaseModel):
    """A customer: who is billed, in one currency, with its addresses, tax and invoicing settings."""

    archived: bool
    """Archived: kept, with what is linked to it, but left out of lists unless asked."""

    created_at: datetime
    """When it was created."""

    custom_properties: dict[str, t.Any]
    """Values of the tenant's customer properties, by key."""

    id: CustomerId
    """The customer's id; paths take it, or the external id."""

    invoicing: CustomerInvoicing
    """How the customer's invoices are issued and sent."""

    name: str
    """A company's name, or a person's full name."""

    tax: CustomerTax
    """How the customer is taxed, and the identifiers its invoices carry."""

    type: CustomerKind
    """A company or a person."""

    updated_at: datetime
    """When it last changed."""

    acquisition: Acquisition | None = None
    """Where the customer came from; absent when nothing was recorded."""

    archived_at: datetime | None = None
    """When it was archived; absent on a live customer."""

    billing_address: Address | None = None
    """The address printed on its invoices, which its tax is computed from."""

    currency: str | None = None
    """What the customer is billed in (ISO 4217); absent until its first subscription, invoice
    or wallet credit sets it."""

    email: str | None = None
    """The billing email."""

    external_id: str | None = None
    """The integrator's own id, unique per tenant; paths take it as the id does."""

    first_name: str | None = None
    """The person's given name; with `last_name`, an individual's name."""

    last_name: str | None = None
    """The person's family name; with `first_name`, an individual's name."""

    phone: str | None = None
    """The customer's phone number, as written."""

    shipping_address: ShippingAddress | None = None
    """Where goods are shipped."""
