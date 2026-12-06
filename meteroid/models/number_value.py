# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class NumberValue(BaseModel):
    """A number feature's value."""

    number: Decimal

    type: t.Literal["number"] = "number"
    """`number`: names this variant of `EntitlementValue`."""


class NumberValueParam(t.TypedDict):
    """The JSON of :class:`NumberValue` as a dict, keyed by its JSON names: methods take either."""

    number: Decimal

    type: t.Literal["number"]
    """`number`: names this variant of `EntitlementValue`."""
