# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .electronic_address import ElectronicAddress
    from .invoicing_entity_id import InvoicingEntityId


@dataclasses.dataclass(kw_only=True)
class CustomerInvoicing(BaseModel):
    """How the customer's invoices are issued and sent."""

    emails: list[str]
    """Where invoices are sent, beside `email`."""

    entity: InvoicingEntityId
    """The invoicing entity issuing them (`GET /api/v2/invoicing-entities/{id}`)."""

    preferred_locales: list[str]
    """Document languages, most preferred first (BCP 47); empty follows the invoicing entity."""

    buyer_reference: str | None = None
    """The reference the customer routes invoices by (a Leitweg-ID), BT-10 of an e-invoice."""

    electronic_address: ElectronicAddress | None = None
    """Where the customer receives e-invoices, BT-49 of an e-invoice."""
