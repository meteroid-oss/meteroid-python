# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_id import AddOnId
    from .charge import Charge
    from .entitlement import Entitlement


@dataclasses.dataclass(kw_only=True)
class AddOn(BaseModel):
    """A charge sold beside a plan: one product, priced per currency and cadence, the
    subscription's cadence picking its price. A plan version offers it (`add_ons`), a
    subscription holds it."""

    archived: bool
    """No longer sold; the subscriptions holding it keep it."""

    charge: Charge
    """Its prices are each in every option (`*`)."""

    code: str
    """Unique per tenant, immutable; paths and plan versions take it in place of the id."""

    created_at: datetime
    """When the add-on was created."""

    entitlements: list[Entitlement]
    """Its rows, canonical; each counts per instance held (seats held for one sold per seat)."""

    id: AddOnId
    """The add-on's id."""

    name: str
    """What a buyer reads, on the portal, checkout and invoices."""

    self_serviceable: bool
    """Customers may add it themselves (portal, checkout)."""

    description: str | None = None
    """What the add-on is, in the tenant's words."""

    max_instances: int | None = None
    """How many a subscription may hold; none: no limit. One charging per seat is held once."""
