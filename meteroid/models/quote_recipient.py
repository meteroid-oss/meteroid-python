# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class QuoteRecipient(BaseModel):
    """Someone on the customer's side who signs the quote."""

    email: str

    name: str


class QuoteRecipientParam(t.TypedDict):
    """The JSON of :class:`QuoteRecipient` as a dict, keyed by its JSON names: methods take either."""

    email: str

    name: str
