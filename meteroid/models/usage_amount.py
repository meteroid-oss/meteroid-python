# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_unit_ref import CreditUnitRef


@dataclasses.dataclass(kw_only=True)
class UsageAmount(BaseModel):
    """An amount in minor units of its currency, or of its credit unit for usage priced in credit."""

    amount: int
    """In minor units of `currency`, or of `credit_unit`."""

    credit_unit: CreditUnitRef | None = None
    """The credit unit; what credit leaves uncovered is invoiced in money, not counted here."""

    currency: str | None = None
    """ISO 4217, for an amount in money; absent beside `credit_unit`."""
