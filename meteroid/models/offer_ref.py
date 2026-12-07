# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .offer_id import OfferId


@dataclasses.dataclass(kw_only=True)
class OfferRef(BaseModel):
    """An offer named by another resource."""

    code: str
    """The offer's code; its id when the code cannot be read."""

    id: OfferId
    """The offer's id."""

    name: str
    """The offer's name."""
