# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class NamedRef(BaseModel):
    """The `NamedRef` object."""

    id: str

    name: str | None = None
