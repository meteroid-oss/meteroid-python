# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .resource_id import ResourceId


@dataclasses.dataclass(kw_only=True)
class ResourceName(BaseModel):
    """A customer's resource: `{"id": "res_…"}` for a stored one, or its type and key value,
    `{"type": "site", "key": "s1"}`, which a check, a snapshot or a usage report may name without
    the resource being stored. Send `id`, or `type` and `key`."""

    id: ResourceId | None | Unset = UNSET
    """A stored resource's id."""

    key: str | None | Unset = UNSET
    """With `type`: the resource's key value (`s1`)."""

    type: str | None | Unset = UNSET
    """With `key`: the resource type's code, or its id."""


class ResourceNameParam(t.TypedDict, total=False):
    """The JSON of :class:`ResourceName` as a dict, keyed by its JSON names: methods take either."""

    id: ResourceId | None
    """A stored resource's id."""

    key: str | None
    """With `type`: the resource's key value (`s1`)."""

    type: str | None
    """With `key`: the resource type's code, or its id."""
