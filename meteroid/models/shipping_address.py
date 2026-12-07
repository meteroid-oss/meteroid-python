# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .address import Address, AddressParam


@dataclasses.dataclass(kw_only=True)
class ShippingAddress(BaseModel):
    """Where goods are shipped: the billing address, or another."""

    address: Address | None = None
    """Where goods are shipped, when not to the billing address."""

    same_as_billing: bool | None = None
    """Goods are shipped to the billing address; `address` is then not read. `false` by default."""


class ShippingAddressParam(t.TypedDict, total=False):
    """The JSON of :class:`ShippingAddress` as a dict, keyed by its JSON names: methods take either."""

    address: Address | AddressParam | None
    """Where goods are shipped, when not to the billing address."""

    same_as_billing: bool
    """Goods are shipped to the billing address; `address` is then not read. `false` by default."""
