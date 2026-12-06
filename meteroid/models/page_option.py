# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PageOption(BaseModel):
    """An option of the page's switch ("Monthly", "Annual")."""

    alias: str
    """The option's alias, as `?option=` takes it."""

    name: str
    """What a visitor reads."""
