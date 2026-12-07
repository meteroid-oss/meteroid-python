# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_entitlement import CustomerEntitlement
    from .snapshot_resource import SnapshotResource


@dataclasses.dataclass(kw_only=True)
class EntitlementSnapshot(BaseModel):
    """Every feature with its levels. `etag` is also the `ETag` header: sent back as
    `If-None-Match`, it answers `304` while the values are the same (usage is not part of it)."""

    attributes_ignored: list[str]
    """Attributes the request asserted that the stored resource holds other values of: the
    stored ones were used."""

    entitlements: list[CustomerEntitlement]

    etag: str

    warnings: list[str]
    """`usage_unavailable`: a level's usage could not be read, its `used` is absent."""

    resource: SnapshotResource | None = None
