# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .electronic_address import ElectronicAddress, ElectronicAddressParam


@dataclasses.dataclass(kw_only=True)
class CustomerInvoicingInput(BaseModel):
    """How the customer's invoices are issued and sent, as written; every field may be left out."""

    buyer_reference: str | None | Unset = UNSET
    """The reference the customer routes invoices by (a Leitweg-ID), BT-10 of an e-invoice."""

    electronic_address: ElectronicAddress | ElectronicAddressParam | None | Unset = (
        UNSET
    )
    """Where the customer receives e-invoices (BT-49)."""

    emails: list[str] | None = None
    """Where invoices are sent, beside `email`; blank ones are dropped."""

    entity: str | None | Unset = UNSET
    """The invoicing entity, by id (`GET /api/v2/invoicing-entities`); the tenant's default when
    left out."""

    preferred_locales: list[str] | None = None
    """BCP 47 tags, most preferred first; one at least must be a language invoices are rendered
    in."""


class CustomerInvoicingInputParam(t.TypedDict, total=False):
    """The JSON of :class:`CustomerInvoicingInput` as a dict, keyed by its JSON names: methods take either."""

    buyer_reference: str | None
    """The reference the customer routes invoices by (a Leitweg-ID), BT-10 of an e-invoice."""

    electronic_address: ElectronicAddress | ElectronicAddressParam | None
    """Where the customer receives e-invoices (BT-49)."""

    emails: list[str]
    """Where invoices are sent, beside `email`; blank ones are dropped."""

    entity: str | None
    """The invoicing entity, by id (`GET /api/v2/invoicing-entities`); the tenant's default when
    left out."""

    preferred_locales: list[str]
    """BCP 47 tags, most preferred first; one at least must be a language invoices are rendered
    in."""
