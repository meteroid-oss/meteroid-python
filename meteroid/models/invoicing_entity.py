# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .address import Address
    from .country_code import CountryCode
    from .invoicing_entity_id import InvoicingEntityId


@dataclasses.dataclass(kw_only=True)
class InvoicingEntity(BaseModel):
    """A legal entity the tenant invoices from: the seller its invoices and credit notes print, with
    its own numbering, currency of account and payment providers."""

    accounting_currency: str
    """ISO 4217: the currency its books are kept in."""

    address: Address
    """Its address, as its documents print it."""

    country: CountryCode
    """ISO 3166-1 alpha-2: where it is established, which its tax follows."""

    default: bool
    """The tenant's default: the one a customer created without `invoicing.entity` is invoiced
    from. One entity of a tenant exactly."""

    id: InvoicingEntityId
    """Its id, `ive_…`: what a customer's `invoicing.entity` names."""

    legal_name: str
    """The seller's legal name, as its documents print it."""

    net_terms: int
    """Days an invoice is due after it is issued, unless its customer or subscription says
    otherwise."""

    legal_number: str | None = None
    """Its national register identifier (SIREN/SIRET, HRB…)."""

    vat_number: str | None = None
    """Its VAT or tax registration number."""
