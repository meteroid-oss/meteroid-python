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
class PlanOwnOffer(BaseModel):
    """The plan's own start offer, written: each of `trial`, `grants` and `eligibility` left out is
    kept as it is (an eligibility alone keeps the grants and their ids). With neither a trial nor
    a grant once written, the plan has no start offer. Shared with other plans, it is copied to
    this one."""

    type: t.Literal["own"] = "own"
    """`own`: names this variant of `PlanOfferInput`."""

    eligibility: OfferEligibility | OfferEligibilityParam | None | Unset = UNSET
    """Whom it is given once; `product_family` for a new start offer."""

    grants: t.Sequence[OfferGrantInput | OfferGrantInputParam] | None | Unset = UNSET
    """Replaces its grants, 50 at most; `[]` removes them."""

    trial: OfferTrialInput | OfferTrialInputParam | None | Unset = UNSET
    """Its trial; `null` removes it."""


class _PlanOwnOfferParamRequired(t.TypedDict):
    type: t.Literal["own"]
    """`own`: names this variant of `PlanOfferInput`."""


class PlanOwnOfferParam(_PlanOwnOfferParamRequired, total=False):
    """The JSON of :class:`PlanOwnOffer` as a dict, keyed by its JSON names: methods take either."""

    eligibility: OfferEligibility | OfferEligibilityParam | None
    """Whom it is given once; `product_family` for a new start offer."""

    grants: t.Sequence[OfferGrantInput | OfferGrantInputParam] | None
    """Replaces its grants, 50 at most; `[]` removes them."""

    trial: OfferTrialInput | OfferTrialInputParam | None
    """Its trial; `null` removes it."""
