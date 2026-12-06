# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .projection_out import ProjectionOut


@dataclasses.dataclass(kw_only=True)
class TimelinePreview(BaseModel):
    """What the edit bills, nothing written."""

    projection: ProjectionOut
