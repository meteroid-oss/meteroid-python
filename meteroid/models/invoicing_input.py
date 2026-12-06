# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class InvoicingInput(BaseModel):
    """How the subscription is invoiced."""

    auto_finalize: bool | None | Unset = UNSET
    """Invoices are finalized and sent without a review; true when left out."""

    charge_automatically: bool | None | Unset = UNSET
    """Invoices are charged to the customer's payment method; true when left out: the invoicing
    entity then needs a payment provider."""

    memo: str | None | Unset = UNSET
    """Printed on every invoice."""

    net_terms: int | None | Unset = UNSET
    """Days an invoice is due after it is issued, 0 to 365; the plan's when left out (due on
    receipt when it sells credit)."""

    purchase_order: str | None | Unset = UNSET
    """The customer's purchase order number, printed on every invoice."""


class InvoicingInputParam(t.TypedDict, total=False):
    """The JSON of :class:`InvoicingInput` as a dict, keyed by its JSON names: methods take either."""

    auto_finalize: bool | None
    """Invoices are finalized and sent without a review; true when left out."""

    charge_automatically: bool | None
    """Invoices are charged to the customer's payment method; true when left out: the invoicing
    entity then needs a payment provider."""

    memo: str | None
    """Printed on every invoice."""

    net_terms: int | None
    """Days an invoice is due after it is issued, 0 to 365; the plan's when left out (due on
    receipt when it sells credit)."""

    purchase_order: str | None
    """The customer's purchase order number, printed on every invoice."""
