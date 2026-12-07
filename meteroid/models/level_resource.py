# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class LevelResource(BaseModel):
    """The resource a level is for: its type's code and its key value."""

    key: str

    type: str
    """The resource type's code."""
