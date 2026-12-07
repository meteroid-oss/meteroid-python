# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CancellableAnytime(BaseModel):
    """Cancelled at any time, the unused part of the period paid in advance given back."""

    type: t.Literal["anytime"] = "anytime"
    """`anytime`: names this variant of `TermCancellation`."""


class CancellableAnytimeParam(t.TypedDict):
    """The JSON of :class:`CancellableAnytime` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["anytime"]
    """`anytime`: names this variant of `TermCancellation`."""
