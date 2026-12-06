# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class CatalogRefInput(BaseModel):
    """A catalog object as a response names it."""

    id: str
    """Its id."""

    code: str | None = None
    """Its code, not read: the id names it."""


class _CatalogRefInputParamRequired(t.TypedDict):
    id: str
    """Its id."""


class CatalogRefInputParam(_CatalogRefInputParamRequired, total=False):
    """The JSON of :class:`CatalogRefInput` as a dict, keyed by its JSON names: methods take either."""

    code: str | None
    """Its code, not read: the id names it."""
