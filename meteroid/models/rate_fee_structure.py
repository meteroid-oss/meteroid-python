# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class RateFeeStructure(BaseModel):
    """The `RateFeeStructure` object."""

    type: t.Literal["RATE"] = "RATE"


class RateFeeStructureParam(t.TypedDict):
    """The JSON of :class:`RateFeeStructure` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["RATE"]
