# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class QuoteMinimumInput(BaseModel):
    """A floor on what the subscription is billed each period."""

    amount: int
    """In minor units of the quote's currency."""

    currency: str | None | Unset = UNSET
    """Checked when sent: the quote's currency."""

    products: list[str] | None | Unset = UNSET
    """The products whose charges count, by code or id; none: every charge."""


class _QuoteMinimumInputParamRequired(t.TypedDict):
    amount: int
    """In minor units of the quote's currency."""


class QuoteMinimumInputParam(_QuoteMinimumInputParamRequired, total=False):
    """The JSON of :class:`QuoteMinimumInput` as a dict, keyed by its JSON names: methods take either."""

    currency: str | None
    """Checked when sent: the quote's currency."""

    products: list[str] | None
    """The products whose charges count, by code or id; none: every charge."""
