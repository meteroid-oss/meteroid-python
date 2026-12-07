# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class NoMinimum(BaseModel):
    """No minimum, the plan's left out."""

    type: t.Literal["none"] = "none"
    """`none`: names this variant of `SubscriptionMinimumInput`."""


class NoMinimumParam(t.TypedDict):
    """The JSON of :class:`NoMinimum` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["none"]
    """`none`: names this variant of `SubscriptionMinimumInput`."""
