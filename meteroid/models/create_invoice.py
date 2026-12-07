# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .invoice_line_input import InvoiceLineInput, InvoiceLineInputParam
    from .new_invoice_status import NewInvoiceStatus, NewInvoiceStatusLiteral


@dataclasses.dataclass(kw_only=True)
class CreateInvoice(BaseModel):
    """A one-off invoice, written by hand: billed beside any subscription."""

    customer: str
    """The customer's id or external id."""

    lines: t.Sequence[InvoiceLineInput | InvoiceLineInputParam]
    """One at least, each with its `name`, `quantity` and `unit_price` (no `id`)."""

    currency: str | None | Unset = UNSET
    """ISO 4217; the customer's when left out."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Validated against the tenant's invoice custom property definitions."""

    due_date: date | None | Unset = UNSET
    """Its net terms from the day it is issued when left out."""

    invoice_date: date | None | Unset = UNSET
    """Today when left out."""

    memo: str | None | Unset = UNSET
    """A note printed on the invoice."""

    purchase_order: str | None | Unset = UNSET
    """The customer's purchase order number, printed on the invoice."""

    status: NewInvoiceStatus | NewInvoiceStatusLiteral | None = None
    """`draft` by default."""


class _CreateInvoiceParamRequired(t.TypedDict):
    customer: str
    """The customer's id or external id."""

    lines: t.Sequence[InvoiceLineInput | InvoiceLineInputParam]
    """One at least, each with its `name`, `quantity` and `unit_price` (no `id`)."""


class CreateInvoiceParam(_CreateInvoiceParamRequired, total=False):
    """The JSON of :class:`CreateInvoice` as a dict, keyed by its JSON names: methods take either."""

    currency: str | None
    """ISO 4217; the customer's when left out."""

    custom_properties: dict[str, t.Any] | None
    """Validated against the tenant's invoice custom property definitions."""

    due_date: date | None
    """Its net terms from the day it is issued when left out."""

    invoice_date: date | None
    """Today when left out."""

    memo: str | None
    """A note printed on the invoice."""

    purchase_order: str | None
    """The customer's purchase order number, printed on the invoice."""

    status: NewInvoiceStatus | NewInvoiceStatusLiteral
    """`draft` by default."""
