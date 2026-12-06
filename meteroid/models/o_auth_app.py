# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .o_auth_app_id import OAuthAppId


@dataclasses.dataclass(kw_only=True)
class OAuthApp(BaseModel):
    """An OAuth application of the platform: what an organization authorizes on the consent screen,
    and the client that exchanges its codes for tokens at `/api/v2/oauth/token`."""

    active: bool
    """An inactive app cannot be authorized."""

    client_id: str
    """The OAuth `client_id` the app's client authenticates with."""

    client_secret_hint: str
    """The secret's last characters, to tell which one a client holds."""

    created_at: datetime

    id: OAuthAppId

    name: str

    redirect_uris: list[str]
    """Where the authorization endpoint may send the code back, matched exactly."""

    scopes: list[str]
    """The scopes the app may be granted (`connect:full`, `billing:read`…), OAuth's own names."""

    updated_at: datetime | None
    """Null: never changed since its creation."""
