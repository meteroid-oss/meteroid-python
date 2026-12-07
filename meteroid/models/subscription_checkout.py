# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .checkout_session_id import CheckoutSessionId


@dataclasses.dataclass(kw_only=True)
class SubscriptionCheckout(BaseModel):
    """The checkout session a subscription created to activate on checkout waits on."""

    id: CheckoutSessionId
    """The session's id: `GET /checkout-sessions/{id}` reads it, and
    `GET /checkout-sessions?subscription=` lists it."""

    url: str | None = None
    """The hosted page the customer pays on, while they can."""
