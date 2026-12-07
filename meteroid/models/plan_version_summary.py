# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .version_status import VersionStatus


@dataclasses.dataclass(kw_only=True)
class PlanVersionSummary(BaseModel):
    """A version of a plan as listed, without its charges: read it whole with
    `GET /plans/{id_or_code}?version=<number>`."""

    created_at: datetime
    """When the version was first written, as a draft."""

    currency: str
    """The version's default currency (ISO 4217). Unused for a plan that bills nothing (free,
    or nothing priced): it is sold in every currency."""

    number: int
    """1 for the first version, counting up."""

    status: VersionStatus
    """Draft, active or superseded."""
