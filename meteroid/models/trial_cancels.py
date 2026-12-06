# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class TrialCancels(BaseModel):
    """The subscription ends with the trial, nothing billed."""

    type: t.Literal["cancel"] = "cancel"
    """`cancel`: names this variant of `TrialAtEnd`."""


class TrialCancelsParam(t.TypedDict):
    """The JSON of :class:`TrialCancels` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["cancel"]
    """`cancel`: names this variant of `TrialAtEnd`."""
