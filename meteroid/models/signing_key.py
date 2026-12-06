# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .signing_key_status import SigningKeyStatus


@dataclasses.dataclass(kw_only=True)
class SigningKey(BaseModel):
    """A key licenses are signed with."""

    created_at: datetime

    kid: str
    """The key id, the `kid` header of the licenses it signs."""

    public_key_pem: str
    """Ed25519 public key, PEM-encoded."""

    retired_at: datetime | None
    """When it was rotated out; none while active."""

    status: SigningKeyStatus
