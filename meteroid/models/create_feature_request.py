# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .create_feature_request_item import (
        CreateFeatureRequestItem,
        CreateFeatureRequestItemParam,
    )
    from .resource_name import ResourceName, ResourceNameParam


@dataclasses.dataclass(kw_only=True)
class CreateFeatureRequest(BaseModel):
    """The `CreateFeatureRequest` object."""

    customer: str
    """The customer, by id or external id."""

    items: t.Sequence[CreateFeatureRequestItem | CreateFeatureRequestItemParam]
    """1 to 20 things asked for, each once."""

    message: str | None | Unset = UNSET

    requested_by: str | None | Unset = UNSET
    """Who asked (an email or a name)."""

    resource: ResourceName | ResourceNameParam | None | Unset = UNSET
    """One of the customer's stored resources the request is about."""

    subscription: str | None | Unset = UNSET
    """One of the customer's subscriptions the request is about, by id or external id."""


class _CreateFeatureRequestParamRequired(t.TypedDict):
    customer: str
    """The customer, by id or external id."""

    items: t.Sequence[CreateFeatureRequestItem | CreateFeatureRequestItemParam]
    """1 to 20 things asked for, each once."""


class CreateFeatureRequestParam(_CreateFeatureRequestParamRequired, total=False):
    """The JSON of :class:`CreateFeatureRequest` as a dict, keyed by its JSON names: methods take either."""

    message: str | None

    requested_by: str | None
    """Who asked (an email or a name)."""

    resource: ResourceName | ResourceNameParam | None
    """One of the customer's stored resources the request is about."""

    subscription: str | None
    """One of the customer's subscriptions the request is about, by id or external id."""
