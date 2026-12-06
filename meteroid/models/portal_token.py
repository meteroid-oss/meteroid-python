# this file is @generated
from __future__ import annotations

import dataclasses
from datetime import datetime

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PortalToken(BaseModel):
    """A token opening the customer portal. A call may return the token of an earlier one with the
    same scopes, with up to 10% less lifetime: rely on `expires_at`."""

    api_url: str
    """The base URL of the API a browser calls with the token."""

    expires_at: datetime
    """When the token stops being accepted."""

    token: str
    """The bearer token the portal and the client API (`api_url`) take."""

    url: str
    """The hosted portal, the token included."""
