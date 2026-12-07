# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .custom_tax_rate import CustomTaxRate, CustomTaxRateParam
    from .tax_status import TaxStatus, TaxStatusLiteral


@dataclasses.dataclass(kw_only=True)
class CustomerTaxInput(BaseModel):
    """How the customer is taxed, as written; every field may be left out."""

    custom_rates: t.Sequence[CustomTaxRate | CustomTaxRateParam] | None = None
    """Tax rates applied to the customer's invoices in place of the computed ones; none by
    default."""

    exemption_reason: str | None | Unset = UNSET
    """The legal mention printed on an exempt customer's invoices."""

    legal_number: str | None | Unset = UNSET
    """The national register identifier (SIREN/SIRET, HRB…), BT-47 of an e-invoice."""

    status: TaxStatus | TaxStatusLiteral | str | None = None
    """How the customer's invoices are taxed; `taxable` by default."""

    vat_number: str | None | Unset = UNSET
    """The customer's VAT or tax identification number; an EU one is checked with VIES."""


class CustomerTaxInputParam(t.TypedDict, total=False):
    """The JSON of :class:`CustomerTaxInput` as a dict, keyed by its JSON names: methods take either."""

    custom_rates: t.Sequence[CustomTaxRate | CustomTaxRateParam]
    """Tax rates applied to the customer's invoices in place of the computed ones; none by
    default."""

    exemption_reason: str | None
    """The legal mention printed on an exempt customer's invoices."""

    legal_number: str | None
    """The national register identifier (SIREN/SIRET, HRB…), BT-47 of an e-invoice."""

    status: TaxStatus | TaxStatusLiteral | str
    """How the customer's invoices are taxed; `taxable` by default."""

    vat_number: str | None
    """The customer's VAT or tax identification number; an EU one is checked with VIES."""
