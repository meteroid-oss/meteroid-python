# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .managed_quantity_id import ManagedQuantityId
    from .on_decrease import OnDecrease
    from .on_increase import OnIncrease


@dataclasses.dataclass(kw_only=True)
class ManagedQuantity(BaseModel):
    """A count a subscription holds and changes over time (seats, licences), shared by every charge
    naming it: a seat change changes it once for all of them."""

    archived: bool
    """Takes no new charge; the subscriptions holding it keep counting and changing it."""

    code: str
    """Unique per tenant, immutable; charges and seat changes name it by it."""

    created_at: datetime
    """When the quantity was created."""

    id: ManagedQuantityId
    """The managed quantity's id."""

    name: str
    """What a buyer reads ("Seats")."""

    on_decrease: OnDecrease
    """When a decrease takes effect, for every subscription counting it."""

    on_increase: OnIncrease
    """When an increase takes effect, for every subscription counting it."""
