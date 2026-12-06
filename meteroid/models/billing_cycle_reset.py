# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class BillingCycleReset(BaseModel):
    """At each renewal of the subscription."""

    type: t.Literal["billing_cycle"] = "billing_cycle"
    """`billing_cycle`: names this variant of `Reset`."""


class BillingCycleResetParam(t.TypedDict):
    """The JSON of :class:`BillingCycleReset` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["billing_cycle"]
    """`billing_cycle`: names this variant of `Reset`."""
