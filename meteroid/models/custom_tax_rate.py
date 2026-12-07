# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CustomTaxRate(BaseModel):
    """A tax rate applied to this customer's invoices in place of the computed ones."""

    name: str
    """The tax's name, printed on the invoice (`VAT`, `GST`)."""

    rate: Decimal
    """A percentage as a decimal string: `"20"` is 20%."""

    tax_code: str
    """The tax's accounting code, kept on the invoice's tax breakdown."""


class CustomTaxRateParam(t.TypedDict):
    """The JSON of :class:`CustomTaxRate` as a dict, keyed by its JSON names: methods take either."""

    name: str
    """The tax's name, printed on the invoice (`VAT`, `GST`)."""

    rate: Decimal
    """A percentage as a decimal string: `"20"` is 20%."""

    tax_code: str
    """The tax's accounting code, kept on the invoice's tax breakdown."""
