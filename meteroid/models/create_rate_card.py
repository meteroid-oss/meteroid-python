# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .denomination_input import DenominationInput, DenominationInputLiteral
    from .unmatched import Unmatched, UnmatchedLiteral


@dataclasses.dataclass(kw_only=True)
class CreateRateCard(BaseModel):
    """A card and what it rates, fixed once created; its rates are set with `PATCH …/rates`."""

    code: str
    """Unique per tenant, immutable."""

    dimensions: list[str]
    """One to four distinct event properties."""

    metric: str
    """The metric rated, by code or id: one that adds up (a sum or a count)."""

    name: str

    credit_unit: str | None | Unset = UNSET
    """The credit unit, by id, of a `credit_unit` card."""

    denomination: DenominationInput | DenominationInputLiteral | None = None

    on_unmatched: Unmatched | UnmatchedLiteral | str | None = None
    """What usage no key matches does: `hold` (the default) keeps the invoice waiting until it
    is rated, `ignore` leaves it unbilled."""

    unit_size: Decimal | None | Unset = UNSET
    """Rates are per this many units; 1 when left out."""


class _CreateRateCardParamRequired(t.TypedDict):
    code: str
    """Unique per tenant, immutable."""

    dimensions: list[str]
    """One to four distinct event properties."""

    metric: str
    """The metric rated, by code or id: one that adds up (a sum or a count)."""

    name: str


class CreateRateCardParam(_CreateRateCardParamRequired, total=False):
    """The JSON of :class:`CreateRateCard` as a dict, keyed by its JSON names: methods take either."""

    credit_unit: str | None
    """The credit unit, by id, of a `credit_unit` card."""

    denomination: DenominationInput | DenominationInputLiteral

    on_unmatched: Unmatched | UnmatchedLiteral | str
    """What usage no key matches does: `hold` (the default) keeps the invoice waiting until it
    is rated, `ignore` leaves it unbilled."""

    unit_size: Decimal | None
    """Rates are per this many units; 1 when left out."""
