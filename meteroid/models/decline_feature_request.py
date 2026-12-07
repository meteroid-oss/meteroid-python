# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .notify_customer import NotifyCustomer, NotifyCustomerParam


@dataclasses.dataclass(kw_only=True)
class DeclineFeatureRequest(BaseModel):
    """The `DeclineFeatureRequest` object."""

    note: str | None | Unset = UNSET
    """An internal note, never shown to the customer."""

    notify_customer: NotifyCustomer | NotifyCustomerParam | None | Unset = UNSET


class DeclineFeatureRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`DeclineFeatureRequest` as a dict, keyed by its JSON names: methods take either."""

    note: str | None
    """An internal note, never shown to the customer."""

    notify_customer: NotifyCustomer | NotifyCustomerParam | None
