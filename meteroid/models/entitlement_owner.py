# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .owner_type import OwnerType, OwnerTypeLiteral


@dataclasses.dataclass(kw_only=True)
class EntitlementOwner(BaseModel):
    """What a row belongs to."""

    id: str
    """The owner's id, of its `type`'s prefix (`plan_…`, `cus_…`)."""

    type: OwnerType
    """What owns the row."""

    name: str | None = None
    """The plan and version's, the add-on's or the customer's name, where known."""


class _EntitlementOwnerParamRequired(t.TypedDict):
    id: str
    """The owner's id, of its `type`'s prefix (`plan_…`, `cus_…`)."""

    type: OwnerType | OwnerTypeLiteral | str
    """What owns the row."""


class EntitlementOwnerParam(_EntitlementOwnerParamRequired, total=False):
    """The JSON of :class:`EntitlementOwner` as a dict, keyed by its JSON names: methods take either."""

    name: str | None
    """The plan and version's, the add-on's or the customer's name, where known."""
