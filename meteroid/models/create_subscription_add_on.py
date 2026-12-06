# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .add_on_override import AddOnOverride, AddOnOverrideParam


@dataclasses.dataclass(kw_only=True)
class CreateSubscriptionAddOn(BaseModel):
    """An add-on bought with a new subscription or quote: at its catalog price, or at its own
    (`override`)."""

    add_on: str
    """The add-on, by code or id."""

    override: AddOnOverride | AddOnOverrideParam | None | Unset = UNSET
    """Its price for this subscription in place of its catalog price; the catalog price when left
    out."""

    quantity: int | None = None
    """Instances held, a whole number from 1 to 2147483647; 1 when left out."""


class _CreateSubscriptionAddOnParamRequired(t.TypedDict):
    add_on: str
    """The add-on, by code or id."""


class CreateSubscriptionAddOnParam(_CreateSubscriptionAddOnParamRequired, total=False):
    """The JSON of :class:`CreateSubscriptionAddOn` as a dict, keyed by its JSON names: methods take either."""

    override: AddOnOverride | AddOnOverrideParam | None
    """Its price for this subscription in place of its catalog price; the catalog price when left
    out."""

    quantity: int
    """Instances held, a whole number from 1 to 2147483647; 1 when left out."""
