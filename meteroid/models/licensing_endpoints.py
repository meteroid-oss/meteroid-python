# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class LicensingEndpoints(BaseModel):
    """The public endpoints your installations talk to."""

    activate_url: str
    """Where an installation activates a license with its activation code."""

    events_url: str
    """Where an installation reports usage events with its license credentials."""

    jwks_url: str
    """The JWKS of the signing keys, to verify licenses with."""

    refresh_url: str
    """Where an installation refreshes its license."""
