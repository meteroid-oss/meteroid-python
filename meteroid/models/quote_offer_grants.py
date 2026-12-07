# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .offer_grant import OfferGrant
    from .offer_ref import OfferRef


@dataclasses.dataclass(kw_only=True)
class QuoteOfferGrants(BaseModel):
    """What a quote's offer gives its subscription."""

    grants: list[OfferGrant]
    """Its grants, in the quote's currency."""

    frozen_at: datetime | None = None
    """When they were frozen, as the quote was sent; absent on a draft, which reads the offer as
    it stands."""

    offer: OfferRef | None = None
    """The offer given; absent when the plan has no start offer."""
