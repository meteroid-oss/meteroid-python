# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class MatrixDimension(BaseModel):
    """The `MatrixDimension` object."""

    key: str

    value: str


class MatrixDimensionParam(t.TypedDict):
    """The JSON of :class:`MatrixDimension` as a dict, keyed by its JSON names: methods take either."""

    key: str

    value: str
