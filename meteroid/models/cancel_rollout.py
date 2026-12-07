# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CancelRollout(BaseModel):
    """The `CancelRollout` object."""

    reason: str | None | Unset = UNSET
    """Why, kept in its activity."""


class CancelRolloutParam(t.TypedDict, total=False):
    """The JSON of :class:`CancelRollout` as a dict, keyed by its JSON names: methods take either."""

    reason: str | None
    """Why, kept in its activity."""
