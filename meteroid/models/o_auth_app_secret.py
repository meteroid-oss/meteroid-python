# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class OAuthAppSecret(BaseModel):
    """A new client secret; the previous one stops working at once."""

    client_secret: str
    """The OAuth `client_secret`, a bearer credential: keep it secret."""

    client_secret_hint: str
    """Its last characters, as the app reads from then on."""
