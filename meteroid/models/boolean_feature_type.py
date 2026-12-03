# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class BooleanFeatureType(BaseModel):
    """The `BooleanFeatureType` object."""

    type: t.Literal["BOOLEAN"] = "BOOLEAN"


class BooleanFeatureTypeParam(t.TypedDict):
    """The JSON of :class:`BooleanFeatureType` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["BOOLEAN"]
