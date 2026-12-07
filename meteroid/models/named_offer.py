# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class NamedOffer(BaseModel):
    """A catalog offer in place of the plan's: refused when the customer already had it."""

    offer: str
    """The offer, by code or id."""

    type: t.Literal["offer"] = "offer"
    """`offer`: names this variant of `SubscriptionOfferInput`."""


class NamedOfferParam(t.TypedDict):
    """The JSON of :class:`NamedOffer` as a dict, keyed by its JSON names: methods take either."""

    offer: str
    """The offer, by code or id."""

    type: t.Literal["offer"]
    """`offer`: names this variant of `SubscriptionOfferInput`."""
