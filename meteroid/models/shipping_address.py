# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .address import Address, AddressParam


@dataclasses.dataclass(kw_only=True)
class ShippingAddress(BaseModel):
    """The `ShippingAddress` object."""

    same_as_billing: bool

    address: Address | None = None


class _ShippingAddressParamRequired(t.TypedDict):
    same_as_billing: bool


class ShippingAddressParam(_ShippingAddressParamRequired, total=False):
    """The JSON of :class:`ShippingAddress` as a dict, keyed by its JSON names: methods take either."""

    address: Address | AddressParam | None
