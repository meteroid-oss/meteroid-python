# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_purchase import AddOnPurchase, AddOnPurchaseParam


@dataclasses.dataclass(kw_only=True)
class AddOnChanges(BaseModel):
    """How an amendment changes the subscription's add-ons."""

    add: t.Sequence[AddOnPurchase | AddOnPurchaseParam] | None = None
    """Add-ons bought."""

    edit: t.Sequence[AddOnPurchase | AddOnPurchaseParam] | None = None
    """Add-ons held at another quantity."""

    remove: list[str] | None = None
    """Add-ons removed, by code."""


class AddOnChangesParam(t.TypedDict, total=False):
    """The JSON of :class:`AddOnChanges` as a dict, keyed by its JSON names: methods take either."""

    add: t.Sequence[AddOnPurchase | AddOnPurchaseParam]
    """Add-ons bought."""

    edit: t.Sequence[AddOnPurchase | AddOnPurchaseParam]
    """Add-ons held at another quantity."""

    remove: list[str]
    """Add-ons removed, by code."""
