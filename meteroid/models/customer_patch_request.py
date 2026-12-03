# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .address import Address, AddressParam
    from .currency import Currency, CurrencyLiteral
    from .custom_tax_rate import CustomTaxRate, CustomTaxRateParam
    from .customer_type import CustomerType, CustomerTypeLiteral
    from .electronic_address import ElectronicAddress, ElectronicAddressParam
    from .invoicing_entity_id import InvoicingEntityId
    from .shipping_address import ShippingAddress, ShippingAddressParam


@dataclasses.dataclass(kw_only=True)
class CustomerPatchRequest(BaseModel):
    """The `CustomerPatchRequest` object."""

    alias: str | None | Unset = UNSET

    billing_address: Address | AddressParam | None | Unset = UNSET

    billing_email: str | None | Unset = UNSET

    buyer_reference: str | None | Unset = UNSET
    """BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German
    public bodies). Required by XRechnung."""

    currency: Currency | CurrencyLiteral | None | Unset = UNSET

    custom_properties: t.Any = None
    """Partial update of custom property values (merge; send a key with `null` to remove it).
    Omit to leave unchanged."""

    custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam] | None | Unset = UNSET

    customer_type: CustomerType | CustomerTypeLiteral | None | Unset = UNSET

    electronic_address: ElectronicAddress | ElectronicAddressParam | None | Unset = (
        UNSET
    )
    """BT-49 — where the buyer receives e-invoices. Omit to leave it unchanged; an empty
    `scheme` and `value` clear it."""

    exemption_reason: str | None | Unset = UNSET
    """Free-text legal exemption mention surfaced on exempt invoices."""

    first_name: str | None | Unset = UNSET

    invoicing_emails: list[str] | None | Unset = UNSET

    invoicing_entity_id: InvoicingEntityId | None | Unset = UNSET

    invoicing_language: str | None | Unset = UNSET
    """Deprecated: use `preferred_locales`. Applied only when `preferred_locales` is absent.

    .. deprecated:: This field is deprecated."""

    is_tax_exempt: bool | None | Unset = UNSET

    last_name: str | None | Unset = UNSET

    legal_number: str | None | Unset = UNSET
    """BT-47 — the buyer's national register identifier (SIREN/SIRET, HRB)."""

    name: str | None | Unset = UNSET

    phone: str | None | Unset = UNSET

    preferred_locales: list[str] | None | Unset = UNSET
    """Preferred document languages, most-preferred first (BCP-47 tags, e.g.
    `["fr-FR", "en"]`); overrides the invoicing entity default. Omit to leave
    unchanged, send `[]` to reset to that default."""

    shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET

    vat_number: str | None | Unset = UNSET


class CustomerPatchRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`CustomerPatchRequest` as a dict, keyed by its JSON names: methods take either."""

    alias: str | None

    billing_address: Address | AddressParam | None

    billing_email: str | None

    buyer_reference: str | None
    """BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German
    public bodies). Required by XRechnung."""

    currency: Currency | CurrencyLiteral | None

    custom_properties: t.Any
    """Partial update of custom property values (merge; send a key with `null` to remove it).
    Omit to leave unchanged."""

    custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam] | None

    customer_type: CustomerType | CustomerTypeLiteral | None

    electronic_address: ElectronicAddress | ElectronicAddressParam | None
    """BT-49 — where the buyer receives e-invoices. Omit to leave it unchanged; an empty
    `scheme` and `value` clear it."""

    exemption_reason: str | None
    """Free-text legal exemption mention surfaced on exempt invoices."""

    first_name: str | None

    invoicing_emails: list[str] | None

    invoicing_entity_id: InvoicingEntityId | None

    invoicing_language: str | None
    """Deprecated: use `preferred_locales`. Applied only when `preferred_locales` is absent."""

    is_tax_exempt: bool | None

    last_name: str | None

    legal_number: str | None
    """BT-47 — the buyer's national register identifier (SIREN/SIRET, HRB)."""

    name: str | None

    phone: str | None

    preferred_locales: list[str] | None
    """Preferred document languages, most-preferred first (BCP-47 tags, e.g.
    `["fr-FR", "en"]`); overrides the invoicing entity default. Omit to leave
    unchanged, send `[]` to reset to that default."""

    shipping_address: ShippingAddress | ShippingAddressParam | None

    vat_number: str | None
