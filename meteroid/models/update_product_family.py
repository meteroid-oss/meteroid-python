# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class UpdateProductFamily(BaseModel):
    """A merge patch."""

    name: str | None | Unset = UNSET
    """1 to 255 characters; left out, unchanged."""


class UpdateProductFamilyParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateProductFamily` as a dict, keyed by its JSON names: methods take either."""

    name: str | None
    """1 to 255 characters; left out, unchanged."""
