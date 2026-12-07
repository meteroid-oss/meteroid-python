# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .license_condition import LicenseCondition


@dataclasses.dataclass(kw_only=True)
class MeLicense(BaseModel):
    """The instance's license as the process that answered holds it: a license stored by another
    process reaches every process within seconds, so a test harness polls it here."""

    condition: LicenseCondition

    entitlements: list[str]
    """The codes of the features it enables."""

    ephemeral: bool
    """Signed for one activation of a reusable code, for a few hours, never renewed."""

    grants_all: bool
    """Signed before entitlements: it grants every feature, listed or not."""

    non_production: bool
    """For dev and staging use only: no Production tenant."""

    suspended_by_production_tenant: bool
    """A non-production license grants nothing while a Production tenant exists."""

    expires_at: datetime | None = None

    id: str | None = None
    """The license's id, while licensed."""
