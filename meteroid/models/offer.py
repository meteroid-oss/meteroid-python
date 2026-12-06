# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .offer_eligibility import OfferEligibility
    from .offer_grant import OfferGrant
    from .offer_id import OfferId
    from .offer_trial import OfferTrial
    from .offer_used_by import OfferUsedBy


@dataclasses.dataclass(kw_only=True)
class Offer(BaseModel):
    """An offer: what a subscription is given beside its plan, a trial, grants or both. Its edits
    reach the subscriptions given it later; those given it keep what they were given."""

    archived: bool

    archived_at: datetime | None

    catalog: bool
    """A catalog offer, listed and named by its code or id; `false`: a plan's own start offer, or
    a discount coupon's, edited on its plan or coupon."""

    code: str
    """Unique per tenant, immutable; paths and every body naming an offer take it in place of
    the id."""

    created_at: datetime

    description: str | None

    eligibility: OfferEligibility

    grants: list[OfferGrant]
    """In the order they were written."""

    id: OfferId

    name: str

    trial: OfferTrial | None
    """`null`: it gives its grants only."""

    updated_at: datetime

    used_by: OfferUsedBy
