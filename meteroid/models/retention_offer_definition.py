# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .coupon_ref import CouponRef
    from .offer_ref import OfferRef
    from .plan_ref import PlanRef
    from .retention_offer_id import RetentionOfferId
    from .retention_offer_kind import RetentionOfferKind


@dataclasses.dataclass(kw_only=True)
class RetentionOfferDefinition(BaseModel):
    """An offer the cancel flow makes for the reasons naming it."""

    archived: bool

    archived_at: datetime | None

    coupon: CouponRef | None
    """A `coupon` offer's coupon."""

    created_at: datetime

    description: str

    id: RetentionOfferId

    kind: RetentionOfferKind
    """Fixed once created."""

    offer: OfferRef | None
    """A `catalog_offer` offer's offer, or the offer a `coupon` offer's coupon gives."""

    plan: PlanRef | None
    """A `plan_change` offer's plan, with the option it moves to; no option: the subscription's
    own when sold in its currency, else the one billing on the same period, else the first."""

    title: str
    """What the customer reads first."""

    unavailable: bool
    """Its coupon or offer is archived, or its plan no longer sells its option: the flow skips
    it."""

    updated_at: datetime
