# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .listing_patch import ListingPatch, ListingPatchParam
    from .plan_offer_input import PlanOfferInput, PlanOfferInputParam


@dataclasses.dataclass(kw_only=True)
class UpdatePlan(BaseModel):
    """A merge patch of the live fields; versions are written through the draft, the status by
    `…/archive` and `…/unarchive`."""

    description: str | None | Unset = UNSET
    """4,096 characters at most; `null` clears it."""

    listing: ListingPatch | ListingPatchParam | None | Unset = UNSET
    """Merged field by field into the plan's listing."""

    name: str | None | Unset = UNSET
    """1 to 255 characters; it cannot be cleared."""

    offer: PlanOfferInput | PlanOfferInputParam | None | Unset = UNSET
    """Its start offer, on every version at once: its own (`own`, what is left out kept), a
    catalog offer (`catalog`); `null` removes it."""

    sold_for: str | None | Unset = UNSET
    """The resource type its subscriptions are for, by code or id; `null`: the customer. A plan
    sold for a type carries no rows across all resources."""


class UpdatePlanParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdatePlan` as a dict, keyed by its JSON names: methods take either."""

    description: str | None
    """4,096 characters at most; `null` clears it."""

    listing: ListingPatch | ListingPatchParam | None
    """Merged field by field into the plan's listing."""

    name: str | None
    """1 to 255 characters; it cannot be cleared."""

    offer: PlanOfferInput | PlanOfferInputParam | None
    """Its start offer, on every version at once: its own (`own`, what is left out kept), a
    catalog offer (`catalog`); `null` removes it."""

    sold_for: str | None
    """The resource type its subscriptions are for, by code or id; `null`: the customer. A plan
    sold for a type carries no rows across all resources."""
