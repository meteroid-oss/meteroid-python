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


@dataclasses.dataclass(kw_only=True)
class UpdateCustomer(BaseModel):
    """A JSON merge patch of a customer (RFC 7396): a field left out is unchanged, `null` clears it,
    an object (an address, `tax`, `invoicing`, `custom_properties`) is merged field by field, a
    list is replaced. Every field of the customer as written may be sent."""

    acquisition: Acquisition | AcquisitionParam | None | Unset = UNSET
    """Recorded as on create: a first touch already recorded is kept."""

    billing_address: Address | AddressParam | None | Unset = UNSET
    """Merged part by part; `null` removes the address."""

    currency: str | None | Unset = UNSET
    """One of the tenant's currencies (ISO 4217). Replaced only while the customer has no live
    subscription, finalized invoice or credits in it; never removed."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Merged by key: `null` removes a property."""

    email: str | None | Unset = UNSET
    """The billing email."""

    external_id: str | None | Unset = UNSET
    """The integrator's own id, unique per tenant; `null` removes it."""

    first_name: str | None | Unset = UNSET
    """The person's given name."""

    invoicing: CustomerInvoicingInput | CustomerInvoicingInputParam | None | Unset = (
        UNSET
    )
    """Merged field by field; `emails` and `preferred_locales` are replaced."""

    last_name: str | None | Unset = UNSET
    """The person's family name."""

    name: str | None | Unset = UNSET
    """A company's name, 1 to 255 characters."""

    phone: str | None | Unset = UNSET
    """The customer's phone number."""

    shipping_address: ShippingAddress | ShippingAddressParam | None | Unset = UNSET
    """Merged field by field; `null` removes it."""

    tax: CustomerTaxInput | CustomerTaxInputParam | None | Unset = UNSET
    """Merged field by field; `custom_rates` is replaced."""

    type: CustomerKind | CustomerKindLiteral | str | None | Unset = UNSET
    """A company or a person."""


class UpdateCustomerParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateCustomer` as a dict, keyed by its JSON names: methods take either."""

    acquisition: Acquisition | AcquisitionParam | None
    """Recorded as on create: a first touch already recorded is kept."""

    billing_address: Address | AddressParam | None
    """Merged part by part; `null` removes the address."""

    currency: str | None
    """One of the tenant's currencies (ISO 4217). Replaced only while the customer has no live
    subscription, finalized invoice or credits in it; never removed."""

    custom_properties: dict[str, t.Any] | None
    """Merged by key: `null` removes a property."""

    email: str | None
    """The billing email."""

    external_id: str | None
    """The integrator's own id, unique per tenant; `null` removes it."""

    first_name: str | None
    """The person's given name."""

    invoicing: CustomerInvoicingInput | CustomerInvoicingInputParam | None
    """Merged field by field; `emails` and `preferred_locales` are replaced."""

    last_name: str | None
    """The person's family name."""

    name: str | None
    """A company's name, 1 to 255 characters."""

    phone: str | None
    """The customer's phone number."""

    shipping_address: ShippingAddress | ShippingAddressParam | None
    """Merged field by field; `null` removes it."""

    tax: CustomerTaxInput | CustomerTaxInputParam | None
    """Merged field by field; `custom_rates` is replaced."""

    type: CustomerKind | CustomerKindLiteral | str | None
    """A company or a person."""
