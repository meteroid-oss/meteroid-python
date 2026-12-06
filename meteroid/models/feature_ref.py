# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .feature_id import FeatureId


@dataclasses.dataclass(kw_only=True)
class FeatureRef(BaseModel):
    """A feature named by another resource."""

    code: str
    """Its code; its id when the code cannot be read."""

    id: FeatureId
    """Its id."""


class FeatureRefParam(t.TypedDict):
    """The JSON of :class:`FeatureRef` as a dict, keyed by its JSON names: methods take either."""

    code: str
    """Its code; its id when the code cannot be read."""

    id: FeatureId
    """Its id."""
