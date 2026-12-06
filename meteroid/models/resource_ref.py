# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .resource_id import ResourceId


@dataclasses.dataclass(kw_only=True)
class ResourceRef(BaseModel):
    """A customer's stored resource named by another resource: its human key is its type's code and
    its key value."""

    id: ResourceId

    key: str
    """The value of the type's key."""

    type: str
    """The resource type's code."""

    name: str | None = None
