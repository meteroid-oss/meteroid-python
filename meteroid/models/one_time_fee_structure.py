# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class OneTimeFeeStructure(BaseModel):
    """The `OneTimeFeeStructure` object."""

    type: t.Literal["ONE_TIME"] = "ONE_TIME"


class OneTimeFeeStructureParam(t.TypedDict):
    """The JSON of :class:`OneTimeFeeStructure` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["ONE_TIME"]
