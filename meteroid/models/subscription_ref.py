# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .subscription_id import SubscriptionId


@dataclasses.dataclass(kw_only=True)
class SubscriptionRef(BaseModel):
    """A subscription named by another resource."""

    id: SubscriptionId
    """The subscription's id."""

    external_id: str | None = None
    """The integrator's own id of the subscription; paths take it in place of the id."""
