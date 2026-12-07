# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CouponAppliesToPatch(BaseModel):
    """A merge patch of the scope: a list sent replaces it."""

    add_ons: list[str] | None | Unset = UNSET
    """The add-ons, by id or code; replaces the list."""

    plans: list[str] | None | Unset = UNSET
    """The plans, by id or code; replaces the list."""


class CouponAppliesToPatchParam(t.TypedDict, total=False):
    """The JSON of :class:`CouponAppliesToPatch` as a dict, keyed by its JSON names: methods take either."""

    add_ons: list[str] | None
    """The add-ons, by id or code; replaces the list."""

    plans: list[str] | None
    """The plans, by id or code; replaces the list."""
