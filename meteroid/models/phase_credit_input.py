# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .credit_scope import CreditScope, CreditScopeLiteral


@dataclasses.dataclass(kw_only=True)
class PhaseCreditInput(BaseModel):
    """The `PhaseCreditInput` object."""

    amount_decimal: Decimal
    """Positive, in the major unit of `currency`, as a decimal string."""

    currency: str
    """ISO 4217."""

    type: t.Literal["credit"] = "credit"
    """`credit`: names this variant of `PhasePromotionInput`."""

    amounts_decimal: dict[str, Decimal] | None = None
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""

    months: int | None | Unset = UNSET
    """How long it is spendable; the whole phase when left out."""

    scope: CreditScope | CreditScopeLiteral | str | None | Unset = UNSET
    """`customer` when left out."""


class _PhaseCreditInputParamRequired(t.TypedDict):
    amount_decimal: Decimal
    """Positive, in the major unit of `currency`, as a decimal string."""

    currency: str
    """ISO 4217."""

    type: t.Literal["credit"]
    """`credit`: names this variant of `PhasePromotionInput`."""


class PhaseCreditInputParam(_PhaseCreditInputParamRequired, total=False):
    """The JSON of :class:`PhaseCreditInput` as a dict, keyed by its JSON names: methods take either."""

    amounts_decimal: dict[str, Decimal]
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""

    months: int | None
    """How long it is spendable; the whole phase when left out."""

    scope: CreditScope | CreditScopeLiteral | str | None
    """`customer` when left out."""
