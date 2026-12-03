# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .currency import Currency, CurrencyLiteral


@dataclasses.dataclass(kw_only=True)
class CreditCostRequest(BaseModel):
    """Money in minor units of `currency`, net of tax."""

    amount: int
    """In minor units of `currency`; zero or positive."""

    currency: Currency | CurrencyLiteral


class CreditCostRequestParam(t.TypedDict):
    """The JSON of :class:`CreditCostRequest` as a dict, keyed by its JSON names: methods take either."""

    amount: int
    """In minor units of `currency`; zero or positive."""

    currency: Currency | CurrencyLiteral
