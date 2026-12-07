# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class InvoicingPatch(BaseModel):
    """How the subscription is invoiced from now on: a field left out is unchanged."""

    auto_finalize: bool | None | Unset = UNSET
    """Invoices are finalized and sent without a review."""

    charge_automatically: bool | None | Unset = UNSET
    """Invoices are charged to the customer's payment method; true needs a payment provider on
    the invoicing entity."""

    memo: str | None | Unset = UNSET
    """Printed on every invoice; `null` clears it."""

    net_terms: int | None | Unset = UNSET
    """Days an invoice is due after it is issued."""

    purchase_order: str | None | Unset = UNSET
    """The customer's purchase order number, printed on every invoice; `null` clears it."""


class InvoicingPatchParam(t.TypedDict, total=False):
    """The JSON of :class:`InvoicingPatch` as a dict, keyed by its JSON names: methods take either."""

    auto_finalize: bool | None
    """Invoices are finalized and sent without a review."""

    charge_automatically: bool | None
    """Invoices are charged to the customer's payment method; true needs a payment provider on
    the invoicing entity."""

    memo: str | None
    """Printed on every invoice; `null` clears it."""

    net_terms: int | None
    """Days an invoice is due after it is issued."""

    purchase_order: str | None
    """The customer's purchase order number, printed on every invoice; `null` clears it."""
