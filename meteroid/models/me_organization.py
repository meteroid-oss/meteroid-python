# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .organization_id import OrganizationId


@dataclasses.dataclass(kw_only=True)
class MeOrganization(BaseModel):
    """The organization the tenant belongs to."""

    id: OrganizationId

    name: str
