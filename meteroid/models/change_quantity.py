# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .seat_activation import SeatActivation, SeatActivationLiteral


@dataclasses.dataclass(kw_only=True)
class ChangeQuantity(BaseModel):
    """A new count of a managed quantity: `set` or `delta`, not both."""

    activation: SeatActivation | SeatActivationLiteral | None = None
    """When an increase is in force: `immediate` (the default) or `on_payment` of its invoice. A
    decrease follows the quantity's policy either way."""

    delta: str | None | Unset = UNSET
    """The change of the count: `"+1"`, `"-2"`."""

    set: str | None | Unset = UNSET
    """The count to hold."""


class _ChangeQuantityParamRequired(t.TypedDict):
    pass


class _ChangeQuantityParamOptional(t.TypedDict, total=False):
    activation: SeatActivation | SeatActivationLiteral
    delta: str | None
    set: str | None


class ChangeQuantityParam(_ChangeQuantityParamRequired, _ChangeQuantityParamOptional):
    """The JSON of :class:`ChangeQuantity` as a dict, keyed by its JSON names: methods take either."""
