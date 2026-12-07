# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .resource_id import ResourceId
    from .resource_type_ref import ResourceTypeRef


@dataclasses.dataclass(kw_only=True)
class Resource(BaseModel):
    """One of what a customer has several of (a site, a workspace), stored with its key, name and
    attributes."""

    archived: bool
    """An archived resource still resolves in checks."""

    attributes: dict[str, str]
    """`{"<attribute>": "<value>"}`, without the type's code; they win over asserted ones."""

    id: ResourceId

    key: str
    """The value of the type's keys (`s1`)."""

    type: ResourceTypeRef

    name: str | None = None
