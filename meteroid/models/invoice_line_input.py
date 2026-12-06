# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class InvoiceLineInput(BaseModel):
    """A line written by hand: `quantity × unit_price`, taxed at `tax_rate`. On a tax-inclusive
    invoice the price includes the tax."""

    description: str | None | Unset = UNSET
    """Printed under its name."""

    end_date: date | None | Unset = UNSET
    """The day after the last it bills; `start_date` on a new line when left out."""

    id: str | None | Unset = UNSET
    """Editing a draft, the `id` of one of its lines: the line is kept (the charge it bills, its
    product), what is sent replacing its value and what is left out keeping it. A line of
    sub-lines (tiers, packages) keeps its quantity and price. Left out: a new line, which
    needs `name`, `quantity` and `unit_price`."""

    name: str | None | Unset = UNSET
    """As printed."""

    quantity: Decimal | None | Unset = UNSET
    """A decimal string."""

    start_date: date | None | Unset = UNSET
    """The days it bills, `end_date` exclusive; the invoice's date on a new line when left out."""

    tax_rate: Decimal | None | Unset = UNSET
    """A percentage, `20` for 20%, from 0 to below 100; 0 on a new line when left out."""

    unit_price: Decimal | None | Unset = UNSET
    """In the currency's major unit."""


class InvoiceLineInputParam(t.TypedDict, total=False):
    """The JSON of :class:`InvoiceLineInput` as a dict, keyed by its JSON names: methods take either."""

    description: str | None
    """Printed under its name."""

    end_date: date | None
    """The day after the last it bills; `start_date` on a new line when left out."""

    id: str | None
    """Editing a draft, the `id` of one of its lines: the line is kept (the charge it bills, its
    product), what is sent replacing its value and what is left out keeping it. A line of
    sub-lines (tiers, packages) keeps its quantity and price. Left out: a new line, which
    needs `name`, `quantity` and `unit_price`."""

    name: str | None
    """As printed."""

    quantity: Decimal | None
    """A decimal string."""

    start_date: date | None
    """The days it bills, `end_date` exclusive; the invoice's date on a new line when left out."""

    tax_rate: Decimal | None
    """A percentage, `20` for 20%, from 0 to below 100; 0 on a new line when left out."""

    unit_price: Decimal | None
    """In the currency's major unit."""
