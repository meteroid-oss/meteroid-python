# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class OfferOfThePlan(BaseModel):
    """The plan's start offer, asked explicitly: refused when the customer already had it."""

    type: t.Literal["plan"] = "plan"
    """`plan`: names this variant of `SubscriptionOfferInput`."""


class OfferOfThePlanParam(t.TypedDict):
    """The JSON of :class:`OfferOfThePlan` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["plan"]
    """`plan`: names this variant of `SubscriptionOfferInput`."""
