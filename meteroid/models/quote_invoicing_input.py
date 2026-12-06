# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class QuoteInvoicingInput(BaseModel):
    """How the subscription it converts to is invoiced."""

    auto_finalize: bool | None | Unset = UNSET
    """True when left out."""

    charge_automatically: bool | None | Unset = UNSET
    """True when left out."""

    memo: str | None | Unset = UNSET

    net_terms: int | None | Unset = UNSET
    """0 to 365; the plan's when left out (due on receipt when it sells credit)."""

    purchase_order: str | None | Unset = UNSET
    """The customer's purchase order number, printed on its subscription's invoices (advanced
    quoting); its signer may also give it when signing."""


class QuoteInvoicingInputParam(t.TypedDict, total=False):
    """The JSON of :class:`QuoteInvoicingInput` as a dict, keyed by its JSON names: methods take either."""

    auto_finalize: bool | None
    """True when left out."""

    charge_automatically: bool | None
    """True when left out."""

    memo: str | None

    net_terms: int | None
    """0 to 365; the plan's when left out (due on receipt when it sells credit)."""

    purchase_order: str | None
    """The customer's purchase order number, printed on its subscription's invoices (advanced
    quoting); its signer may also give it when signing."""
