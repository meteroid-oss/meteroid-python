# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .checkout_session import CheckoutSession
    from .customer_ref import CustomerRef
    from .payment_transaction_id import PaymentTransactionId
    from .plan_ref import PlanRef
    from .resource_ref import ResourceRef


@dataclasses.dataclass(kw_only=True)
class CheckoutPaymentKeptAsCreditEventData(BaseModel):
    """A self-serve checkout was paid but its subscription could not be created (its resource was
    sold meanwhile, or is no longer the customer's): the payment is kept as the customer's credit
    and the session is cancelled."""

    amount: int
    """Credited to the customer, in minor units of `currency`."""

    checkout_session: CheckoutSession
    """The checkout session, cancelled, as `GET /checkout-sessions/{id}` reads it."""

    currency: str

    customer: CustomerRef

    payment: PaymentTransactionId
    """The payment kept as credit."""

    reason: str
    """Why the subscription was refused."""

    plan: PlanRef | None = None
    """The plan the session sold, with its version."""

    resource: ResourceRef | None = None
    """The resource the subscription was for; absent for the whole customer."""
