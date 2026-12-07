# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CouponPropertyMatch(BaseModel):
    """The customer's custom property `key` holds one of `values`."""

    key: str
    """The key of a customer custom property."""

    values: list[str]
    """The values it may hold, one at least."""


class CouponPropertyMatchParam(t.TypedDict):
    """The JSON of :class:`CouponPropertyMatch` as a dict, keyed by its JSON names: methods take either."""

    key: str
    """The key of a customer custom property."""

    values: list[str]
    """The values it may hold, one at least."""
