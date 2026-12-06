# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class BooleanFeature(BaseModel):
    """On or off."""

    type: t.Literal["boolean"] = "boolean"
    """`boolean`: names this variant of `FeatureType`."""


class BooleanFeatureParam(t.TypedDict):
    """The JSON of :class:`BooleanFeature` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["boolean"]
    """`boolean`: names this variant of `FeatureType`."""
