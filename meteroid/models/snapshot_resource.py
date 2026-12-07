# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .resource_id import ResourceId


@dataclasses.dataclass(kw_only=True)
class SnapshotResource(BaseModel):
    """The resource a snapshot is for."""

    key: str
    """The key value named."""

    type: str
    """The type's code."""

    id: ResourceId | None = None
    """A stored resource's id; absent for one named ad hoc."""
