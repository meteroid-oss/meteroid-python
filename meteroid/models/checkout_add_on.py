# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_ref import AddOnRef


@dataclasses.dataclass(kw_only=True)
class CheckoutAddOn(BaseModel):
    """An add-on the checkout buys."""

    add_on: AddOnRef
    """The add-on bought."""

    quantity: int
    """Instances bought, a whole number."""
