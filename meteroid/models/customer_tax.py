# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .custom_tax_rate import CustomTaxRate
    from .tax_status import TaxStatus
    from .vat_number_status import VatNumberStatus


@dataclasses.dataclass(kw_only=True)
class CustomerTax(BaseModel):
    """How the customer is taxed, and the identifiers its invoices carry."""

    custom_rates: list[CustomTaxRate]
    """Tax rates applied to the customer's invoices in place of the computed ones; empty when
    the computed ones apply."""

    status: TaxStatus
    """How the customer's invoices are taxed."""

    exemption_reason: str | None = None
    """The legal mention printed on an exempt customer's invoices."""

    legal_number: str | None = None
    """The national register identifier (SIREN/SIRET, HRB…), BT-47 of an e-invoice."""

    vat_number: str | None = None
    """The customer's VAT or tax identification number, printed on its invoices."""

    vat_number_status: VatNumberStatus | None = None
    """The VIES check of `vat_number`; absent when there is none to check."""
