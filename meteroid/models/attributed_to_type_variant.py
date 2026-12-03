# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class AttributedToTypeVariant(BaseModel):
    """The `AttributedToTypeVariant` object."""

    kind: t.Literal["type"] = "type"

    type_id: str

    property: str | None = None


class _AttributedToTypeVariantParamRequired(t.TypedDict):
    kind: t.Literal["type"]

    type_id: str


class AttributedToTypeVariantParam(_AttributedToTypeVariantParamRequired, total=False):
    """The JSON of :class:`AttributedToTypeVariant` as a dict, keyed by its JSON names: methods take either."""

    property: str | None
