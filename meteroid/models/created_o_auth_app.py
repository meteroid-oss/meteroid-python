# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .o_auth_app_id import OAuthAppId


@dataclasses.dataclass(kw_only=True)
class CreatedOAuthApp(BaseModel):
    """The app created, with its client secret: shown once, never read again (rotate it for
    another)."""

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

    client_secret: str
    """The OAuth `client_secret`, a bearer credential: keep it secret."""
