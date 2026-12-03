# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .checkout_session_id import CheckoutSessionId
    from .customer_id import CustomerId
    from .payment_transaction_id import PaymentTransactionId
    from .plan_version_id import PlanVersionId
    from .resource_id import ResourceId


@dataclasses.dataclass(kw_only=True)
class CheckoutPaymentKeptAsCreditEventData(BaseModel):
    """A self-serve checkout was paid but its subscription could not be created (its resource was
    sold meanwhile, or is no longer the customer's): the payment is kept as the customer's credit
    and the checkout is cancelled."""

    amount: int
    """Credited to the customer, in the currency's minor units."""

    checkout_session_id: CheckoutSessionId

    currency: str

    customer_id: CustomerId

    payment_id: PaymentTransactionId
    """The payment kept as credit."""

    reason: str
    """Why the subscription was refused."""

    plan_version_id: PlanVersionId | None = None
    """The plan version the checkout sold."""

    resource_id: ResourceId | None = None
    """The resource the subscription was for; absent for the whole customer."""
