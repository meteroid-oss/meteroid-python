# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ProductFamilyCreateRequest(BaseModel):
    """The `ProductFamilyCreateRequest` object."""

    name: str


class ProductFamilyCreateRequestParam(t.TypedDict):
    """The JSON of :class:`ProductFamilyCreateRequest` as a dict, keyed by its JSON names: methods take either."""

    name: str
