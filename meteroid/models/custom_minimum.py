# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CustomMinimum(BaseModel):
    """A minimum of its own in place of the plan's (Enterprise)."""

    amount: int
    """Billed at least each period, in minor units of the subscription's currency."""

    type: t.Literal["custom"] = "custom"
    """`custom`: names this variant of `SubscriptionMinimumInput`."""

    products: list[str] | None | Unset = UNSET
    """The products whose charges count, by code or id; every charge when left out."""


class _CustomMinimumParamRequired(t.TypedDict):
    amount: int
    """Billed at least each period, in minor units of the subscription's currency."""

    type: t.Literal["custom"]
    """`custom`: names this variant of `SubscriptionMinimumInput`."""


class CustomMinimumParam(_CustomMinimumParamRequired, total=False):
    """The JSON of :class:`CustomMinimum` as a dict, keyed by its JSON names: methods take either."""

    products: list[str] | None
    """The products whose charges count, by code or id; every charge when left out."""
