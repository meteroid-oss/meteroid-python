# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .offer_eligibility import OfferEligibility
    from .offer_grant import OfferGrant
    from .offer_id import OfferId
    from .offer_trial import OfferTrial


@dataclasses.dataclass(kw_only=True)
class PlanOffer(BaseModel):
    """A plan's start offer: what a subscription created on the plan is given unless it asks
    another offer or none, once per what `eligibility` says (R-188). It reads at
    `GET /offers/{id}` too."""

    catalog: bool
    """A catalog offer the plan names; false for the plan's own."""

    code: str
    """Its code: a catalog offer's names it in `offer`."""

    eligibility: OfferEligibility

    grants: list[OfferGrant]
    """What it gives beside its trial."""

    id: OfferId
    """The offer's id."""

    name: str
    """Its name."""

    trial: OfferTrial | None
    """Its trial; null when it gives none."""
