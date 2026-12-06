# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .resource_type_id import ResourceTypeId


@dataclasses.dataclass(kw_only=True)
class ResourceType(BaseModel):
    """What a customer has several of (a site, a workspace): the keys identifying one, and the
    attributes entitlement conditions read."""

    archived: bool
    """Archived: it still resolves in checks, and takes no new resource nor row."""

    attributes: dict[str, list[str]]
    """Each attribute with its closed list of values."""

    code: str
    """Immutable: conditions name attributes as ``.<attribute>`, paths as ``=<key>`."""

    created_at: datetime

    id: ResourceTypeId

    keys: list[str]
    """The identifying keys, the canonical one first, then its aliases."""

    name: str
    """What one is called (`Site`)."""

    plural_name: str
    """What several are called (`Sites`)."""

    archived_at: datetime | None = None
    """When it was archived; absent when it is not."""
