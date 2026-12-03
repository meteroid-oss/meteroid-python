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
class CustomerUpdateRequest(BaseModel):
    """The `CustomerUpdateRequest` object."""

    custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam]

    invoicing_emails: list[str]

    invoicing_entity_id: InvoicingEntityId

    alias: str | None | Unset = UNSET

    billing_address: Address | AddressParam | None | Unset = UNSET

    billing_email: str | None | Unset = UNSET

    buyer_reference: str | None | Unset = UNSET
    """BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German
    public bodies). Required by XRechnung."""

    currency: Currency | CurrencyLiteral | None | Unset = UNSET
    """Omit to keep the stored value. Fixed once the customer has a live subscription, a
    finalized invoice or credits in it; never removed."""

    custom_properties: t.Any = None
    """User-defined custom property values (full replace). Omit to leave unchanged."""

    customer_type: CustomerType | CustomerTypeLiteral | None | Unset = UNSET
    """`INDIVIDUAL` requires `first_name`, `last_name`, and a billing-address country.
    Omit to keep the stored type — a full replace never silently reclassifies a customer."""

    electronic_address: ElectronicAddress | ElectronicAddressParam | None | Unset = (
        UNSET
    )
    """BT-49 — where the buyer receives e-invoices. A full replace: omit it to clear it."""

    exemption_reason: str | None | Unset = UNSET
    """Free-text legal exemption mention surfaced on exempt invoices."""

    first_name: str | None | Unset = UNSET
    """Omit to keep the stored value (a full replace does not blank a person's name)."""

    invoicing_language: str | None | Unset = UNSET
    """Deprecated: use `preferred_locales`. Applied only when `preferred_locales` is absent.

    .. deprecated:: This field is deprecated."""

    is_tax_exempt: bool | None | Unset = UNSET

    last_name: str | None | Unset = UNSET

    legal_number: str | None | Unset = UNSET
    """BT-47 — the buyer's national register identifier (SIREN/SIRET, HRB)."""

    name: str | None = None
    """Required for `COMPANY`. Ignored for `INDIVIDUAL`: derived from `first_name` + `last_name`."""

    phone: str | None | Unset = UNSET

    preferred_locales: list[str] | None | Unset = UNSET
    """Preferred document languages, most-preferred first (BCP-47 tags, e.g.
    `["fr-FR", "en"]`); overrides the invoicing entity default. Omit or send `[]` to
    reset to that default (full-replace update)."""

    shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET

    vat_number: str | None | Unset = UNSET


class _CustomerUpdateRequestParamRequired(t.TypedDict):
    custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam]

    invoicing_emails: list[str]

    invoicing_entity_id: InvoicingEntityId


class CustomerUpdateRequestParam(_CustomerUpdateRequestParamRequired, total=False):
    """The JSON of :class:`CustomerUpdateRequest` as a dict, keyed by its JSON names: methods take either."""

    alias: str | None

    billing_address: Address | AddressParam | None

    billing_email: str | None

    buyer_reference: str | None
    """BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German
    public bodies). Required by XRechnung."""

    currency: Currency | CurrencyLiteral | None
    """Omit to keep the stored value. Fixed once the customer has a live subscription, a
    finalized invoice or credits in it; never removed."""

    custom_properties: t.Any
    """User-defined custom property values (full replace). Omit to leave unchanged."""

    customer_type: CustomerType | CustomerTypeLiteral | None
    """`INDIVIDUAL` requires `first_name`, `last_name`, and a billing-address country.
    Omit to keep the stored type — a full replace never silently reclassifies a customer."""

    electronic_address: ElectronicAddress | ElectronicAddressParam | None
    """BT-49 — where the buyer receives e-invoices. A full replace: omit it to clear it."""

    exemption_reason: str | None
    """Free-text legal exemption mention surfaced on exempt invoices."""

    first_name: str | None
    """Omit to keep the stored value (a full replace does not blank a person's name)."""

    invoicing_language: str | None
    """Deprecated: use `preferred_locales`. Applied only when `preferred_locales` is absent."""

    is_tax_exempt: bool | None

    last_name: str | None

    legal_number: str | None
    """BT-47 — the buyer's national register identifier (SIREN/SIRET, HRB)."""

    name: str
    """Required for `COMPANY`. Ignored for `INDIVIDUAL`: derived from `first_name` + `last_name`."""

    phone: str | None

    preferred_locales: list[str] | None
    """Preferred document languages, most-preferred first (BCP-47 tags, e.g.
    `["fr-FR", "en"]`); overrides the invoicing entity default. Omit or send `[]` to
    reset to that default (full-replace update)."""

    shipping_address: ShippingAddress | ShippingAddressParam | None

    vat_number: str | None
