# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .invoice_line_input import InvoiceLineInput, InvoiceLineInputParam


@dataclasses.dataclass(kw_only=True)
class UpdateInvoice(BaseModel):
    """A JSON merge patch of an invoice: its custom properties at any status; its lines, memo,
    purchase order and due date while it is a draft."""

    auto_collection: bool | None | Unset = UNSET
    """A draft's or an unpaid issued invoice's. `false`: no automatic charge is made, neither its
    first nor a retry; set back to `true`, its next attempt is planned as the dunning policy
    would have."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Merged into the invoice's: a key sent `null` is removed. Validated against the tenant's
    invoice custom property definitions."""

    due_date: date | None | Unset = UNSET
    """A draft's; `null`: its net terms from the day it is issued."""

    lines: t.Sequence[InvoiceLineInput | InvoiceLineInputParam] | None | Unset = UNSET
    """A draft's lines, all of them (a list replaces): a line kept is named by its `id`, a line
    left out is removed, a line without an `id` is added. The draft then finalizes from these
    lines as written, no longer priced again from the usage."""

    memo: str | None | Unset = UNSET
    """A draft's; `null` clears it."""

    purchase_order: str | None | Unset = UNSET
    """A draft's; `null` clears it."""


class UpdateInvoiceParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateInvoice` as a dict, keyed by its JSON names: methods take either."""

    auto_collection: bool | None
    """A draft's or an unpaid issued invoice's. `false`: no automatic charge is made, neither its
    first nor a retry; set back to `true`, its next attempt is planned as the dunning policy
    would have."""

    custom_properties: dict[str, t.Any] | None
    """Merged into the invoice's: a key sent `null` is removed. Validated against the tenant's
    invoice custom property definitions."""

    due_date: date | None
    """A draft's; `null`: its net terms from the day it is issued."""

    lines: t.Sequence[InvoiceLineInput | InvoiceLineInputParam] | None
    """A draft's lines, all of them (a list replaces): a line kept is named by its `id`, a line
    left out is removed, a line without an `id` is added. The draft then finalizes from these
    lines as written, no longer priced again from the usage."""

    memo: str | None
    """A draft's; `null` clears it."""

    purchase_order: str | None
    """A draft's; `null` clears it."""
