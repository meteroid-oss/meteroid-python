# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .listing import Listing
    from .plan_id import PlanId
    from .plan_offer import PlanOffer
    from .plan_status import PlanStatus
    from .plan_type import PlanType
    from .plan_version import PlanVersion
    from .product_family_ref import ProductFamilyRef
    from .resource_type_ref import ResourceTypeRef


@dataclasses.dataclass(kw_only=True)
class Plan(BaseModel):
    """A plan: a price sheet sold in versions. Its live fields (name, description, listing) change
    in place; what it bills is in its versions, written through a draft and published."""

    archived: bool
    """`status` is `archived`, as every archivable resource says it."""

    code: str
    """Unique per tenant, immutable; paths take it in place of the id."""

    created_at: datetime
    """When the plan was created."""

    family: ProductFamilyRef
    """The product family it is sold in."""

    has_draft: bool
    """A draft is being written: read it with `?version=draft`."""

    id: PlanId
    """The plan's id, `plan_…`."""

    listing: Listing
    """How it reads on its family's pricing page and self-serve ladder."""

    name: str
    """What a buyer reads, on the pricing page, the portal and invoices."""

    status: PlanStatus
    """Draft, active, inactive or archived."""

    type: PlanType
    """Standard, free or custom."""

    active_version: int | None = None
    """The number of the version new subscriptions get."""

    description: str | None = None
    """What the plan is, in the tenant's words."""

    offer: PlanOffer | None = None
    """Its start offer, the same on every version: a trial, grants or both; absent when it has
    none."""

    sold_for: ResourceTypeRef | None = None
    """The resource type its subscriptions are for; none: the customer."""

    version: PlanVersion | None = None
    """The version asked (`?version=`); left out of lists."""
