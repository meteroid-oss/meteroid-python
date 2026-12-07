# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ApplyOffer(BaseModel):
    """A catalog offer given to a running subscription."""

    offer: str
    """The catalog offer, by code or id."""


class ApplyOfferParam(t.TypedDict):
    """The JSON of :class:`ApplyOffer` as a dict, keyed by its JSON names: methods take either."""

    offer: str
    """The catalog offer, by code or id."""
