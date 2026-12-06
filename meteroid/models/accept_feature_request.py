# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .feature_request_grant_input import (
        FeatureRequestGrantInput,
        FeatureRequestGrantInputParam,
    )
    from .notify_customer import NotifyCustomer, NotifyCustomerParam


@dataclasses.dataclass(kw_only=True)
class AcceptFeatureRequest(BaseModel):
    """The `AcceptFeatureRequest` object."""

    grants: (
        t.Sequence[FeatureRequestGrantInput | FeatureRequestGrantInputParam]
        | None
        | Unset
    ) = UNSET
    """The overrides to grant. Left out, every feature as asked (a plan, an add-on or a product
    asked for is handled outside the request); `[]` grants none (an upgrade answers it)."""

    note: str | None | Unset = UNSET
    """An internal note, never shown to the customer."""

    notify_customer: NotifyCustomer | NotifyCustomerParam | None | Unset = UNSET


class AcceptFeatureRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`AcceptFeatureRequest` as a dict, keyed by its JSON names: methods take either."""

    grants: t.Sequence[FeatureRequestGrantInput | FeatureRequestGrantInputParam] | None
    """The overrides to grant. Left out, every feature as asked (a plan, an add-on or a product
    asked for is handled outside the request); `[]` grants none (an upgrade answers it)."""

    note: str | None
    """An internal note, never shown to the customer."""

    notify_customer: NotifyCustomer | NotifyCustomerParam | None
