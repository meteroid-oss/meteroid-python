# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .offer_eligibility import OfferEligibility, OfferEligibilityParam
    from .offer_grant_input import OfferGrantInput, OfferGrantInputParam
    from .offer_trial_input import OfferTrialInput, OfferTrialInputParam


@dataclasses.dataclass(kw_only=True)
class CreateOffer(BaseModel):
    """The `CreateOffer` object."""

    name: str
    """1 to 200 characters."""

    code: str | None | Unset = UNSET
    """Unique per tenant, immutable; the name's slug when left out."""

    description: str | None | Unset = UNSET
    """1,000 characters at most."""

    eligibility: OfferEligibility | OfferEligibilityParam | None | Unset = UNSET
    """`{"once_per": "offer"}` when left out."""

    grants: t.Sequence[OfferGrantInput | OfferGrantInputParam] | None = None
    """50 at most. An offer gives a trial, grants or both."""

    trial: OfferTrialInput | OfferTrialInputParam | None | Unset = UNSET
    """Left out, the offer gives its grants only."""


class _CreateOfferParamRequired(t.TypedDict):
    name: str
    """1 to 200 characters."""


class CreateOfferParam(_CreateOfferParamRequired, total=False):
    """The JSON of :class:`CreateOffer` as a dict, keyed by its JSON names: methods take either."""

    code: str | None
    """Unique per tenant, immutable; the name's slug when left out."""

    description: str | None
    """1,000 characters at most."""

    eligibility: OfferEligibility | OfferEligibilityParam | None
    """`{"once_per": "offer"}` when left out."""

    grants: t.Sequence[OfferGrantInput | OfferGrantInputParam]
    """50 at most. An offer gives a trial, grants or both."""

    trial: OfferTrialInput | OfferTrialInputParam | None
    """Left out, the offer gives its grants only."""
