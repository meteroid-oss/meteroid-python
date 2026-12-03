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
class CustomerCreateRequest(BaseModel):
    """The `CustomerCreateRequest` object."""

    alias: str | None | Unset = UNSET

    billing_address: Address | AddressParam | None | Unset = UNSET

    billing_email: str | None | Unset = UNSET

    buyer_reference: str | None | Unset = UNSET
    """BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German
    public bodies). Required by XRechnung."""

    connected_account_id: str | None | Unset = UNSET

    currency: Currency | CurrencyLiteral | None | Unset = UNSET
    """One of the tenant's currencies. Omitted: the first subscription, invoice or wallet
    credit sets it."""

    custom_properties: t.Any = None
    """User-defined custom property values, keyed by definition `key`. Validated against the
    tenant's `CUSTOMER` property definitions. Omit to leave unset."""

    custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam] | None = None

    customer_type: CustomerType | CustomerTypeLiteral | None = None
    """`INDIVIDUAL` requires `first_name`, `last_name`, and a billing-address country."""

    electronic_address: ElectronicAddress | ElectronicAddressParam | None | Unset = (
        UNSET
    )
    """BT-49 — where the buyer receives e-invoices."""

    exemption_reason: str | None | Unset = UNSET
    """Free-text legal exemption mention surfaced on exempt invoices."""

    first_name: str | None | Unset = UNSET

    invoicing_emails: list[str] | None = None

    invoicing_entity_id: InvoicingEntityId | None | Unset = UNSET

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
    `["fr-FR", "en"]`); overrides the invoicing entity default. The first one the
    renderer has a template for wins, so an unsupported entry alongside a supported
    one just falls through; a list of only unsupported ones is rejected."""

    shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET

    signup_product_family_id: str | None | Unset = UNSET

    subscribe_to_signup_plan: bool | None = None
    """Subscribes the customer to the sign-up plan of `signup_product_family_id`, or of the only
    product line that has one. Needs the customer portal's self-service."""

    vat_number: str | None | Unset = UNSET


class CustomerCreateRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`CustomerCreateRequest` as a dict, keyed by its JSON names: methods take either."""

    alias: str | None

    billing_address: Address | AddressParam | None

    billing_email: str | None

    buyer_reference: str | None
    """BT-10 — the reference the buyer routes invoices by (a Leitweg-ID for German
    public bodies). Required by XRechnung."""

    connected_account_id: str | None

    currency: Currency | CurrencyLiteral | None
    """One of the tenant's currencies. Omitted: the first subscription, invoice or wallet
    credit sets it."""

    custom_properties: t.Any
    """User-defined custom property values, keyed by definition `key`. Validated against the
    tenant's `CUSTOMER` property definitions. Omit to leave unset."""

    custom_taxes: t.Sequence[CustomTaxRate | CustomTaxRateParam]

    customer_type: CustomerType | CustomerTypeLiteral
    """`INDIVIDUAL` requires `first_name`, `last_name`, and a billing-address country."""

    electronic_address: ElectronicAddress | ElectronicAddressParam | None
    """BT-49 — where the buyer receives e-invoices."""

    exemption_reason: str | None
    """Free-text legal exemption mention surfaced on exempt invoices."""

    first_name: str | None

    invoicing_emails: list[str]

    invoicing_entity_id: InvoicingEntityId | None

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
    `["fr-FR", "en"]`); overrides the invoicing entity default. The first one the
    renderer has a template for wins, so an unsupported entry alongside a supported
    one just falls through; a list of only unsupported ones is rejected."""

    shipping_address: ShippingAddress | ShippingAddressParam | None

    signup_product_family_id: str | None

    subscribe_to_signup_plan: bool
    """Subscribes the customer to the sign-up plan of `signup_product_family_id`, or of the only
    product line that has one. Needs the customer portal's self-service."""

    vat_number: str | None
