# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CreditBalanceEffectiveEntitlementValue(BaseModel):
    """A limit counted from a credit balance: whether it may draw on the balance, and what is left."""

    enabled: bool

    type: t.Literal["CREDIT_BALANCE"] = "CREDIT_BALANCE"

    remaining: Decimal | None = None
    """The credit in the feature's unit the deciding subscription can spend, never below 0."""
