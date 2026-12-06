# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .api_token_id import ApiTokenId
    from .me_key_kind import MeKeyKind


@dataclasses.dataclass(kw_only=True)
class MeKey(BaseModel):
    """The API key of the request, never its secret."""

    created_at: datetime
    """When the API key was created."""

    id: ApiTokenId

    kind: MeKeyKind

    name: str
