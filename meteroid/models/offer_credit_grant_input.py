# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .credit_scope import CreditScope, CreditScopeLiteral
    from .offer_grant_window_input import (
        OfferGrantWindowInput,
        OfferGrantWindowInputParam,
    )


@dataclasses.dataclass(kw_only=True)
class OfferCreditGrantInput(BaseModel):
    """Promotional credit for the window, as written."""

    amount_decimal: Decimal
    """Positive, in the major unit of `currency`."""

    currency: str
    """ISO 4217."""

    type: t.Literal["credit"] = "credit"
    """`credit`: names this variant of `OfferGrantInput`."""

    window: OfferGrantWindowInput | OfferGrantWindowInputParam

    amounts_decimal: dict[str, Decimal] | None = None
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""

    scope: CreditScope | CreditScopeLiteral | str | None | Unset = UNSET
    """`customer` when left out."""


class _OfferCreditGrantInputParamRequired(t.TypedDict):
    amount_decimal: Decimal
    """Positive, in the major unit of `currency`."""

    currency: str
    """ISO 4217."""

    type: t.Literal["credit"]
    """`credit`: names this variant of `OfferGrantInput`."""

    window: OfferGrantWindowInput | OfferGrantWindowInputParam


class OfferCreditGrantInputParam(_OfferCreditGrantInputParamRequired, total=False):
    """The JSON of :class:`OfferCreditGrantInput` as a dict, keyed by its JSON names: methods take either."""

    amounts_decimal: dict[str, Decimal]
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""

    scope: CreditScope | CreditScopeLiteral | str | None
    """`customer` when left out."""
