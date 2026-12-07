# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .custom_property_config import CustomPropertyConfig
    from .custom_property_definition_id import CustomPropertyDefinitionId
    from .custom_property_entity import CustomPropertyEntity
    from .custom_property_type import CustomPropertyType


@dataclasses.dataclass(kw_only=True)
class CustomPropertyDefinition(BaseModel):
    """A custom property: the key a resource's `custom_properties` holds its value under, and what
    that value may be."""

    archived: bool
    """Archived: no longer checked on writes; the values held are kept."""

    config: CustomPropertyConfig
    """What a value is checked against, beside its type."""

    created_at: datetime
    """When it was created."""

    display_order: int
    """Where the dashboard shows it, lowest first."""

    entity_type: CustomPropertyEntity
    """The resource it applies to; immutable."""

    id: CustomPropertyDefinitionId
    """The definition's id."""

    key: str
    """Unique among the live definitions of its entity type, immutable."""

    name: str
    """The property's name, as the dashboard shows it."""

    required: bool
    """A resource of its type is refused without a value."""

    type: CustomPropertyType
    """Immutable."""

    archived_at: datetime | None = None
    """When it was archived; absent on a live definition."""

    default_value: t.Any = None
    """The value a resource created without one gets."""

    description: str | None = None
    """What the property is for."""

    updated_at: datetime | None = None
    """When it last changed; absent when it never did."""
