# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class NoTrial(BaseModel):
    """No trial, whatever the chosen offer gives."""

    type: t.Literal["none"] = "none"
    """`none`: names this variant of `SubscriptionTrialInput`."""


class NoTrialParam(t.TypedDict):
    """The JSON of :class:`NoTrial` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["none"]
    """`none`: names this variant of `SubscriptionTrialInput`."""
