# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .resource_type import ResourceType


@dataclasses.dataclass(kw_only=True)
class ResourceTypeList(BaseModel):
    """A tenant has few types: the list is not paged."""

    data: list[ResourceType]
    """The types, by code."""
