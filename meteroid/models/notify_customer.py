# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class NotifyCustomer(BaseModel):
    """An email to the customer: sent only when given."""

    message: str


class NotifyCustomerParam(t.TypedDict):
    """The JSON of :class:`NotifyCustomer` as a dict, keyed by its JSON names: methods take either."""

    message: str
