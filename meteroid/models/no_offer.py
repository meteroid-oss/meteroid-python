# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class NoOffer(BaseModel):
    """No offer: no grants, and a trial only when `trial` asks one."""

    type: t.Literal["none"] = "none"
    """`none`: names this variant of `SubscriptionOfferInput`."""


class NoOfferParam(t.TypedDict):
    """The JSON of :class:`NoOffer` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["none"]
    """`none`: names this variant of `SubscriptionOfferInput`."""
