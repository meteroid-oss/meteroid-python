# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .named_offer import NamedOffer, NamedOfferParam
from .no_offer import NoOffer, NoOfferParam
from .offer_of_the_plan import OfferOfThePlan, OfferOfThePlanParam

SubscriptionOfferInput: t.TypeAlias = t.Annotated[
    OfferOfThePlan | NoOffer | NamedOffer | UnknownVariant,
    Discriminator(
        "type",
        {
            "plan": OfferOfThePlan,
            "none": NoOffer,
            "offer": NamedOffer,
        },
    ),
]
"""What a new subscription is given beside its plan: the plan's start offer, none, or a catalog
offer. Left out: the plan's start offer, nothing when the customer already had it. Its trial
is the offer's unless `trial` asks none or its own.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

SubscriptionOfferInputParam: t.TypeAlias = (
    OfferOfThePlanParam | NoOfferParam | NamedOfferParam
)
"""The JSON of a :data:`SubscriptionOfferInput` variant as a dict, its `type` naming it: methods take either."""
