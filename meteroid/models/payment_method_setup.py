# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .payment_method_setup_type import PaymentMethodSetupType


@dataclasses.dataclass(kw_only=True)
class PaymentMethodSetup(BaseModel):
    """Where to send the customer's browser to add the payment method."""

    type: PaymentMethodSetupType

    url: str
    """The provider's page (Mollie, GoCardless, Stancer), or the portal's form for a provider
    whose form mounts in a page (Stripe). Single use: start a new set-up for a new attempt."""
