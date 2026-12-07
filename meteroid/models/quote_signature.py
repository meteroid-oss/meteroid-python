# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .signer_role import SignerRole


@dataclasses.dataclass(kw_only=True)
class QuoteSignature(BaseModel):
    """The `QuoteSignature` object."""

    email: str

    name: str

    role: SignerRole

    signed_at: datetime

    title: str | None = None
