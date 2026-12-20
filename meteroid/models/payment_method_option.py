# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .payment_method_setup_type import PaymentMethodSetupType


@dataclasses.dataclass(kw_only=True)
class PaymentMethodOption(BaseModel):
    """A payment method the customer may set up, per their invoicing entity's providers."""

    available: bool
    """Whether a set-up starts; when not, `unavailable_reason` says why, as the customer may
    read it (a provider refusing the customer's details)."""

    type: PaymentMethodSetupType

    unavailable_reason: str | None = None
