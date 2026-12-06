# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_end import AddOnEnd
    from .add_on_ref import AddOnRef
    from .offer_grant_id import OfferGrantId
    from .offer_grant_window import OfferGrantWindow


@dataclasses.dataclass(kw_only=True)
class OfferAddOnGrant(BaseModel):
    """An add-on given free for the window."""

    add_on: AddOnRef

    at_end: AddOnEnd

    id: OfferGrantId

    quantity: int

    type: t.Literal["add_on"] = "add_on"
    """`add_on`: names this variant of `OfferGrant`."""

    window: OfferGrantWindow
