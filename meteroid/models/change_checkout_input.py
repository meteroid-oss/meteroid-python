# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class ChangeCheckoutInput(BaseModel):
    """Where the customer goes back to from the checkout selling a plan change."""

    cancel_url: str | None | Unset = UNSET
    """On leaving without paying (http or https)."""

    success_url: str | None | Unset = UNSET
    """After paying (http or https)."""


class ChangeCheckoutInputParam(t.TypedDict, total=False):
    """The JSON of :class:`ChangeCheckoutInput` as a dict, keyed by its JSON names: methods take either."""

    cancel_url: str | None
    """On leaving without paying (http or https)."""

    success_url: str | None
    """After paying (http or https)."""
