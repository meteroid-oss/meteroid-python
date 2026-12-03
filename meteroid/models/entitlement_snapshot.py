# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .snapshot_entitlement import SnapshotEntitlement


@dataclasses.dataclass(kw_only=True)
class EntitlementSnapshot(BaseModel):
    """Every feature with its levels. `etag` is also the `ETag` header: send it back as
    `If-None-Match` to get a 304 while nothing changed."""

    attributes_ignored: list[str]
    """Asserted attributes the stored resource's own overrode."""

    data: list[SnapshotEntitlement]

    etag: str

    warnings: list[str]
    """`usage_unavailable`: a level's usage could not be read, its `used` is absent."""
