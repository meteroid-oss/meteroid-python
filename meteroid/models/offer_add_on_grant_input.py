# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_end_input import AddOnEndInput, AddOnEndInputParam
    from .offer_grant_window_input import (
        OfferGrantWindowInput,
        OfferGrantWindowInputParam,
    )


@dataclasses.dataclass(kw_only=True)
class OfferAddOnGrantInput(BaseModel):
    """An add-on given free for the window, as written."""

    add_on: str
    """The add-on, by code or id."""

    type: t.Literal["add_on"] = "add_on"
    """`add_on`: names this variant of `OfferGrantInput`."""

    window: OfferGrantWindowInput | OfferGrantWindowInputParam

    at_end: AddOnEndInput | AddOnEndInputParam | None = None
    """`remove` when left out; `keep` stays at its catalog price (`price` is not taken here)."""

    quantity: int | None = None
    """1 when left out."""


class _OfferAddOnGrantInputParamRequired(t.TypedDict):
    add_on: str
    """The add-on, by code or id."""

    type: t.Literal["add_on"]
    """`add_on`: names this variant of `OfferGrantInput`."""

    window: OfferGrantWindowInput | OfferGrantWindowInputParam


class OfferAddOnGrantInputParam(_OfferAddOnGrantInputParamRequired, total=False):
    """The JSON of :class:`OfferAddOnGrantInput` as a dict, keyed by its JSON names: methods take either."""

    at_end: AddOnEndInput | AddOnEndInputParam
    """`remove` when left out; `keep` stays at its catalog price (`price` is not taken here)."""

    quantity: int
    """1 when left out."""
