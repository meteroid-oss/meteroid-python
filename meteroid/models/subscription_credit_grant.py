# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime
from decimal import Decimal

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .credit_grant_id import CreditGrantId
    from .credit_scope import CreditScope
    from .grant_dates import GrantDates
    from .offer_grant_id import OfferGrantId
    from .offer_grant_source import OfferGrantSource
    from .offer_grant_window import OfferGrantWindow
    from .subscription_grant_status import SubscriptionGrantStatus


@dataclasses.dataclass(kw_only=True)
class SubscriptionCreditGrant(BaseModel):
    """A credit grant on the subscription."""

    amount_decimal: Decimal
    """In the major unit of `currency`."""

    applied_at: datetime

    credit_grant: CreditGrantId | None
    """The credit grant funded; null until the subscription starts."""

    currency: str
    """ISO 4217."""

    dates: GrantDates

    id: OfferGrantId
    """The offer's grant."""

    scope: CreditScope

    source: OfferGrantSource

    status: SubscriptionGrantStatus

    type: t.Literal["credit"] = "credit"
    """`credit`: names this variant of `SubscriptionGrant`."""

    window: OfferGrantWindow

    amounts_decimal: dict[str, Decimal] | None = None
    """The amount in other currencies, by ISO 4217 code: a subscription in a currency with no amount is not given it."""
