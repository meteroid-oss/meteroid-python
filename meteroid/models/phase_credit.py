# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_scope import CreditScope, CreditScopeLiteral


@dataclasses.dataclass(kw_only=True)
class PhaseCredit(BaseModel):
    """The `PhaseCredit` object."""

    amount_decimal: Decimal
    """In the major unit of `currency`, as a decimal string."""

    currency: str

    scope: CreditScope

    type: t.Literal["credit"] = "credit"
    """`credit`: names this variant of `PhasePromotion`."""

    amounts_decimal: dict[str, Decimal] | None = None
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""

    months: int | None = None


class _PhaseCreditParamRequired(t.TypedDict):
    amount_decimal: Decimal
    """In the major unit of `currency`, as a decimal string."""

    currency: str

    scope: CreditScope | CreditScopeLiteral | str

    type: t.Literal["credit"]
    """`credit`: names this variant of `PhasePromotion`."""


class PhaseCreditParam(_PhaseCreditParamRequired, total=False):
    """The JSON of :class:`PhaseCredit` as a dict, keyed by its JSON names: methods take either."""

    amounts_decimal: dict[str, Decimal]
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""

    months: int
