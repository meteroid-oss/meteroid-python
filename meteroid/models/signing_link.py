# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .signing_role import SigningRole


@dataclasses.dataclass(kw_only=True)
class SigningLink(BaseModel):
    """A signer's own link to the quote's page."""

    email: str

    name: str

    role: SigningRole

    url: str
