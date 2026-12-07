# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PreviousAttributes(BaseModel):
    """What the change behind an `*.updated` event replaced, beside its `data`."""

    custom_properties: dict[str, t.Any] | None = None
    """The previous value of each custom property the change set, replaced or removed (`null`
    where it was unset)."""
