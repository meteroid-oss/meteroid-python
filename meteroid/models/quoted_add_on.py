# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_override import AddOnOverride
    from .add_on_ref import AddOnRef


@dataclasses.dataclass(kw_only=True)
class QuotedAddOn(BaseModel):
    """An add-on the quote sells."""

    add_on: AddOnRef

    name: str

    quantity: int

    override: AddOnOverride | None = None
    """Its price when the quote sells it at its own, not one of the add-on's, as a write takes
    it; absent at the add-on's price."""
