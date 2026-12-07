# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class RequestAddOn(BaseModel):
    """The `RequestAddOn` object."""

    add_on: str
    """The add-on, by code or id."""

    type: t.Literal["add_on"] = "add_on"
    """`add_on`: names this variant of `CreateFeatureRequestItem`."""

    trial_days: int | None | Unset = UNSET
    """Asks for a trial of so many days (1 to 365)."""


class _RequestAddOnParamRequired(t.TypedDict):
    add_on: str
    """The add-on, by code or id."""

    type: t.Literal["add_on"]
    """`add_on`: names this variant of `CreateFeatureRequestItem`."""


class RequestAddOnParam(_RequestAddOnParamRequired, total=False):
    """The JSON of :class:`RequestAddOn` as a dict, keyed by its JSON names: methods take either."""

    trial_days: int | None
    """Asks for a trial of so many days (1 to 365)."""
