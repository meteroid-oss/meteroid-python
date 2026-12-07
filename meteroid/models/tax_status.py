# this file is @generated
import typing as t

from ..serialization import StrEnum


class TaxStatus(StrEnum):
    """How the customer's invoices are taxed: normally, not at all (with an `exemption_reason`), or
    with the tax due by the customer (reverse charge). `taxable`: taxed at the rates that apply
    (the default); `exempt`: no tax, the `exemption_reason` printed; `reverse_charge`: no tax
    charged, the customer accounts for it."""

    TAXABLE = "taxable"
    EXEMPT = "exempt"
    REVERSE_CHARGE = "reverse_charge"


TaxStatusLiteral: t.TypeAlias = t.Literal["taxable", "exempt", "reverse_charge"]
"""The values of :class:`TaxStatus`, which arguments take as plain strings too."""
