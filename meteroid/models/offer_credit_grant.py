# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_scope import CreditScope
    from .offer_grant_id import OfferGrantId
    from .offer_grant_window import OfferGrantWindow


@dataclasses.dataclass(kw_only=True)
class OfferCreditGrant(BaseModel):
    """Promotional credit, spendable for the window."""

    amount_decimal: Decimal
    """In the major unit of `currency`."""

    currency: str
    """ISO 4217. A subscription in a currency with no amount is not given it when the offer is
    its plan's asked by default, and refused it when the offer is named or given by a code."""

    id: OfferGrantId

    scope: CreditScope

    type: t.Literal["credit"] = "credit"
    """`credit`: names this variant of `OfferGrant`."""

    window: OfferGrantWindow

    amounts_decimal: dict[str, Decimal] | None = None
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""
