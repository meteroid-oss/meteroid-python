# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .resource_type_id import ResourceTypeId


@dataclasses.dataclass(kw_only=True)
class ResourceTypeRef(BaseModel):
    """A resource type named by another resource."""

    code: str
    """Its code; its id when the code cannot be read."""

    id: ResourceTypeId
    """Its id."""
