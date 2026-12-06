# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class QuoteCountersigner(BaseModel):
    """Someone on the seller's side who signs after the customer."""

    email: str

    name: str

    automatic: bool | None = None
    """Signed on the seller's behalf as soon as the customer has signed."""

    title: str | None = None


class _QuoteCountersignerParamRequired(t.TypedDict):
    email: str

    name: str


class QuoteCountersignerParam(_QuoteCountersignerParamRequired, total=False):
    """The JSON of :class:`QuoteCountersigner` as a dict, keyed by its JSON names: methods take either."""

    automatic: bool
    """Signed on the seller's behalf as soon as the customer has signed."""

    title: str
