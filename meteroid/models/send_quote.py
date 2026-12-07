# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class SendQuote(BaseModel):
    """Who to send the quote to: every recipient and manual countersigner when `recipient` is left
    out."""

    message: str | None | Unset = UNSET
    """Added to the email."""

    recipient: str | None | Unset = UNSET
    """One recipient's or countersigner's email."""


class SendQuoteParam(t.TypedDict, total=False):
    """The JSON of :class:`SendQuote` as a dict, keyed by its JSON names: methods take either."""

    message: str | None
    """Added to the email."""

    recipient: str | None
    """One recipient's or countersigner's email."""
