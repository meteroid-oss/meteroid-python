# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .offer_once_per import OfferOncePer, OfferOncePerLiteral


@dataclasses.dataclass(kw_only=True)
class OfferEligibility(BaseModel):
    """Who may be given the offer: its trial and every grant, once per what `once_per` says."""

    once_per: OfferOncePer


class OfferEligibilityParam(t.TypedDict):
    """The JSON of :class:`OfferEligibility` as a dict, keyed by its JSON names: methods take either."""

    once_per: OfferOncePer | OfferOncePerLiteral | str
