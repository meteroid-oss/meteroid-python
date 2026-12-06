# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AddOnPurchase(BaseModel):
    """An add-on bought with the subscription, or added by an amendment."""

    add_on: str
    """The add-on, by code or id."""

    quantity: int | None = None
    """Instances held, a whole number from 1 to 2147483647; 1 when left out."""


class _AddOnPurchaseParamRequired(t.TypedDict):
    add_on: str
    """The add-on, by code or id."""


class AddOnPurchaseParam(_AddOnPurchaseParamRequired, total=False):
    """The JSON of :class:`AddOnPurchase` as a dict, keyed by its JSON names: methods take either."""

    quantity: int
    """Instances held, a whole number from 1 to 2147483647; 1 when left out."""
