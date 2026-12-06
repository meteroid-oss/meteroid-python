# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class SubscriptionCredit(BaseModel):
    """Credit that only one subscription can use."""

    credit_on_account: int
    """Its credit on account, in minor units of the wallet."""

    subscription: SubscriptionRef
    """The subscription it pays the charges of."""
