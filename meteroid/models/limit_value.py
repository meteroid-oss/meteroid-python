# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class LimitValue(BaseModel):
    """A limit's value: at most `limit`."""

    limit: Decimal
    """Not negative."""

    type: t.Literal["limit"] = "limit"
    """`limit`: names this variant of `EntitlementValue`."""


class LimitValueParam(t.TypedDict):
    """The JSON of :class:`LimitValue` as a dict, keyed by its JSON names: methods take either."""

    limit: Decimal
    """Not negative."""

    type: t.Literal["limit"]
    """`limit`: names this variant of `EntitlementValue`."""
