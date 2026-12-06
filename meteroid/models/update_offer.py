# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .offer_eligibility import OfferEligibility, OfferEligibilityParam
    from .offer_grant_input import OfferGrantInput, OfferGrantInputParam
    from .offer_trial_patch import OfferTrialPatch, OfferTrialPatchParam


@dataclasses.dataclass(kw_only=True)
class UpdateOffer(BaseModel):
    """A merge patch of a catalog offer: a field left out is unchanged, `null` clears it
    (`description`, `trial`); `grants` sent replaces them all."""

    description: str | None | Unset = UNSET

    eligibility: OfferEligibility | OfferEligibilityParam | None | Unset = UNSET

    grants: t.Sequence[OfferGrantInput | OfferGrantInputParam] | None | Unset = UNSET

    name: str | None | Unset = UNSET

    trial: OfferTrialPatch | OfferTrialPatchParam | None | Unset = UNSET


class UpdateOfferParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateOffer` as a dict, keyed by its JSON names: methods take either."""

    description: str | None

    eligibility: OfferEligibility | OfferEligibilityParam | None

    grants: t.Sequence[OfferGrantInput | OfferGrantInputParam] | None

    name: str | None

    trial: OfferTrialPatch | OfferTrialPatchParam | None
