# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ResourceTypeAttribution(BaseModel):
    """The subscriptions for a resource of `resource_type` bill the usage of the events naming it;
    the customer's bill the rest."""

    resource_type: str
    """The resource type, by code (id or code on input)."""

    type: t.Literal["resource_type"] = "resource_type"
    """`resource_type`: names this variant of `AttributedTo`."""

    property: str | None = None
    """The event property holding the resource's key; none: the type's keys."""


class _ResourceTypeAttributionParamRequired(t.TypedDict):
    resource_type: str
    """The resource type, by code (id or code on input)."""

    type: t.Literal["resource_type"]
    """`resource_type`: names this variant of `AttributedTo`."""


class ResourceTypeAttributionParam(_ResourceTypeAttributionParamRequired, total=False):
    """The JSON of :class:`ResourceTypeAttribution` as a dict, keyed by its JSON names: methods take either."""

    property: str | None
    """The event property holding the resource's key; none: the type's keys."""
