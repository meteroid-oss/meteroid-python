# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class DuplicateQuote(BaseModel):
    """The `DuplicateQuote` object."""

    customer: str | None | Unset = UNSET
    """The new draft's customer (its id or its external id); the quote's when left out. Another
    customer's draft has no recipients."""


class DuplicateQuoteParam(t.TypedDict, total=False):
    """The JSON of :class:`DuplicateQuote` as a dict, keyed by its JSON names: methods take either."""

    customer: str | None
    """The new draft's customer (its id or its external id); the quote's when left out. Another
    customer's draft has no recipients."""
