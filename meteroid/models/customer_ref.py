# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_id import CustomerId


@dataclasses.dataclass(kw_only=True)
class CustomerRef(BaseModel):
    """A customer named by another resource."""

    id: CustomerId
    """The customer's id."""

    name: str
    """The customer's name."""

    external_id: str | None = None
    """The integrator's own id of the customer, which requests may name it by."""
