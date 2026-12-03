# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class LinkedSegmentationMatrix(BaseModel):
    """The `LinkedSegmentationMatrix` object."""

    dimension1_key: str

    dimension2_key: str

    type: t.Literal["LINKED"] = "LINKED"

    values: dict[str, list[str]]


class LinkedSegmentationMatrixParam(t.TypedDict):
    """The JSON of :class:`LinkedSegmentationMatrix` as a dict, keyed by its JSON names: methods take either."""

    dimension1_key: str

    dimension2_key: str

    type: t.Literal["LINKED"]

    values: dict[str, list[str]]
