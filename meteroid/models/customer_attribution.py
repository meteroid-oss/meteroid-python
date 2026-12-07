# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CustomerAttribution(BaseModel):
    """The customer's subscriptions bill the usage, whatever resource an event names."""

    type: t.Literal["customer"] = "customer"
    """`customer`: names this variant of `AttributedTo`."""


class CustomerAttributionParam(t.TypedDict):
    """The JSON of :class:`CustomerAttribution` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["customer"]
    """`customer`: names this variant of `AttributedTo`."""
