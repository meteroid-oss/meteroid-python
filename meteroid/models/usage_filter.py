# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class UsageFilter(BaseModel):
    """Deprecated: usage filters are replaced by resources. A subscription for a resource
    (`resource_id`) bills the events of the metrics attributed to its type that carry its key."""

    property: str
    """Event property name, e.g. `api_key`."""

    value: str
    """Value the property must have."""


class UsageFilterParam(t.TypedDict):
    """The JSON of :class:`UsageFilter` as a dict, keyed by its JSON names: methods take either."""

    property: str
    """Event property name, e.g. `api_key`."""

    value: str
    """Value the property must have."""
