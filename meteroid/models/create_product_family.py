# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class CreateProductFamily(BaseModel):
    """A product family to create."""

    name: str
    """1 to 255 characters."""

    code: str | None | Unset = UNSET
    """Unique per tenant, immutable; the name's slug when left out."""


class _CreateProductFamilyParamRequired(t.TypedDict):
    name: str
    """1 to 255 characters."""


class CreateProductFamilyParam(_CreateProductFamilyParamRequired, total=False):
    """The JSON of :class:`CreateProductFamily` as a dict, keyed by its JSON names: methods take either."""

    code: str | None
    """Unique per tenant, immutable; the name's slug when left out."""
