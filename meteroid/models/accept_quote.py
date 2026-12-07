# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class AcceptQuote(BaseModel):
    """Who accepted the quote for the customer outside the portal (on paper, in another signing
    tool): their signature, recorded in their name."""

    email: str

    name: str
    """1 to 255 characters."""

    note: str | None | Unset = UNSET
    """How and where it was accepted (the signed document's reference), kept with the
    signature; 4,096 characters at most."""

    title: str | None | Unset = UNSET


class _AcceptQuoteParamRequired(t.TypedDict):
    email: str

    name: str
    """1 to 255 characters."""


class AcceptQuoteParam(_AcceptQuoteParamRequired, total=False):
    """The JSON of :class:`AcceptQuote` as a dict, keyed by its JSON names: methods take either."""

    note: str | None
    """How and where it was accepted (the signed document's reference), kept with the
    signature; 4,096 characters at most."""

    title: str | None
