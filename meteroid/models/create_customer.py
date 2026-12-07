# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .acquisition import Acquisition, AcquisitionParam
    from .address import Address, AddressParam
    from .customer_invoicing_input import (
        CustomerInvoicingInput,
        CustomerInvoicingInputParam,
    )
    from .customer_kind import CustomerKind, CustomerKindLiteral
    from .customer_tax_input import CustomerTaxInput, CustomerTaxInputParam
    from .shipping_address import ShippingAddress, ShippingAddressParam
    from .signup_input import SignupInput, SignupInputParam


@dataclasses.dataclass(kw_only=True)
class CreateCustomer(BaseModel):
    """A customer as written: the body of `POST /customers`, and what a merge patch of
    `PATCH /customers/{id_or_external_id}` applies to."""

    acquisition: Acquisition | AcquisitionParam | None | Unset = UNSET
    """Where the customer came from."""

    billing_address: Address | AddressParam | None | Unset = UNSET
    """The address printed on its invoices; an individual needs one with a `country`."""

    currency: str | None | Unset = UNSET
    """One of the tenant's currencies (ISO 4217), read in upper case. Omitted: the customer's
    first subscription, invoice or wallet credit sets it."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Values of the tenant's customer properties, by key, checked against their definitions
    (`GET /custom-property-definitions`)."""

    email: str | None | Unset = UNSET
    """The billing email."""

    external_id: str | None | Unset = UNSET
    """The integrator's own id, unique per tenant (`409 code_taken` when another customer has
    it), which paths then take. 1 to 255 bytes, never starting like a customer id (`cus_`)."""

    first_name: str | None | Unset = UNSET
    """The person's given name; required, with `last_name`, for an individual."""

    invoicing: CustomerInvoicingInput | CustomerInvoicingInputParam | None = None
    """How its invoices are issued and sent; the tenant's default invoicing entity when left
    out."""

    last_name: str | None | Unset = UNSET
    """The person's family name; required, with `first_name`, for an individual."""

    name: str | None | Unset = UNSET
    """Required for a company, 1 to 255 characters; a person's is made of `first_name` and
    `last_name`."""

    phone: str | None | Unset = UNSET
    """The customer's phone number, kept as written."""

    shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET
    """Where goods are shipped."""

    signup: SignupInput | SignupInputParam | None | Unset = UNSET
    """On creation only: subscribes the customer to a product family's sign-up plan, both
    written or neither. Needs the portal self-service feature, and a restricted key the
    subscriptions write permission as well."""

    tax: CustomerTaxInput | CustomerTaxInputParam | None = None
    """How the customer is taxed; taxable, with no identifier, when left out."""

    type: CustomerKind | CustomerKindLiteral | str | None = None
    """A company or a person; `company` by default."""


class CreateCustomerParam(t.TypedDict, total=False):
    """The JSON of :class:`CreateCustomer` as a dict, keyed by its JSON names: methods take either."""

    acquisition: Acquisition | AcquisitionParam | None
    """Where the customer came from."""

    billing_address: Address | AddressParam | None
    """The address printed on its invoices; an individual needs one with a `country`."""

    currency: str | None
    """One of the tenant's currencies (ISO 4217), read in upper case. Omitted: the customer's
    first subscription, invoice or wallet credit sets it."""

    custom_properties: dict[str, t.Any] | None
    """Values of the tenant's customer properties, by key, checked against their definitions
    (`GET /custom-property-definitions`)."""

    email: str | None
    """The billing email."""

    external_id: str | None
    """The integrator's own id, unique per tenant (`409 code_taken` when another customer has
    it), which paths then take. 1 to 255 bytes, never starting like a customer id (`cus_`)."""

    first_name: str | None
    """The person's given name; required, with `last_name`, for an individual."""

    invoicing: CustomerInvoicingInput | CustomerInvoicingInputParam
    """How its invoices are issued and sent; the tenant's default invoicing entity when left
    out."""

    last_name: str | None
    """The person's family name; required, with `first_name`, for an individual."""

    name: str | None
    """Required for a company, 1 to 255 characters; a person's is made of `first_name` and
    `last_name`."""

    phone: str | None
    """The customer's phone number, kept as written."""

    shipping_address: ShippingAddress | ShippingAddressParam | None
    """Where goods are shipped."""

    signup: SignupInput | SignupInputParam | None
    """On creation only: subscribes the customer to a product family's sign-up plan, both
    written or neither. Needs the portal self-service feature, and a restricted key the
    subscriptions write permission as well."""

    tax: CustomerTaxInput | CustomerTaxInputParam
    """How the customer is taxed; taxable, with no identifier, when left out."""

    type: CustomerKind | CustomerKindLiteral | str
    """A company or a person; `company` by default."""
