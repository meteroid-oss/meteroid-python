# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .add_on_ref import AddOnRef
    from .discount_value import DiscountValue
    from .offer_grant_id import OfferGrantId
    from .offer_grant_window import OfferGrantWindow


@dataclasses.dataclass(kw_only=True)
class OfferDiscountGrant(BaseModel):
    """A discount on each invoice in its window, on the whole invoice or only on some add-ons' lines."""

    add_ons: list[AddOnRef]
    """Only these add-ons' lines; the whole invoice when empty."""

    discount: DiscountValue

    id: OfferGrantId

    type: t.Literal["discount"] = "discount"
    """`discount`: names this variant of `OfferGrant`."""

    window: OfferGrantWindow
