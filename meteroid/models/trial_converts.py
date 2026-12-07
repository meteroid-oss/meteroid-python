# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class TrialConverts(BaseModel):
    """The subscription goes on, billed from the trial's end."""

    type: t.Literal["convert"] = "convert"
    """`convert`: names this variant of `QuoteTrialAtEnd`."""


class TrialConvertsParam(t.TypedDict):
    """The JSON of :class:`TrialConverts` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["convert"]
    """`convert`: names this variant of `QuoteTrialAtEnd`."""
