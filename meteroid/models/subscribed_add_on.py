# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_ref import AddOnRef


@dataclasses.dataclass(kw_only=True)
class SubscribedAddOn(BaseModel):
    """An add-on the subscription holds."""

    add_on: AddOnRef
    """The add-on held."""

    name: str
    """Its name on invoices."""

    quantity: int
    """Instances held, a whole number: the one count v2 reads as an integer."""
