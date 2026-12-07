# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class Minimum(BaseModel):
    """A floor on what a subscription is billed each period."""

    amount: int
    """In minor units of `currency`."""

    currency: str | None = None
    """The version's currency; refused when another is sent."""

    products: list[str] | None = None
    """The products whose charges count, by code; none: every charge."""


class _MinimumParamRequired(t.TypedDict):
    amount: int
    """In minor units of `currency`."""


class MinimumParam(_MinimumParamRequired, total=False):
    """The JSON of :class:`Minimum` as a dict, keyed by its JSON names: methods take either."""

    currency: str
    """The version's currency; refused when another is sent."""

    products: list[str]
    """The products whose charges count, by code; none: every charge."""
