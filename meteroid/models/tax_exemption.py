# this file is @generated
import typing as t

from ..serialization import StrEnum


class TaxExemption(StrEnum):
    """Why a tax applies at no rate: `reverse_charge`, the tax is due by the customer;
    `tax_exempt`, the customer is exempt; `not_registered`, no tax applied and no reason is known
    (no country, tax resolved outside Meteroid…); `export`, sold outside the seller's territory;
    `no_vat_territory`, taxable where VAT does not apply in the seller's own territory."""

    REVERSE_CHARGE = "reverse_charge"
    TAX_EXEMPT = "tax_exempt"
    NOT_REGISTERED = "not_registered"
    EXPORT = "export"
    NO_VAT_TERRITORY = "no_vat_territory"


TaxExemptionLiteral: t.TypeAlias = t.Literal[
    "reverse_charge", "tax_exempt", "not_registered", "export", "no_vat_territory"
]
"""The values of :class:`TaxExemption`, which arguments take as plain strings too."""
