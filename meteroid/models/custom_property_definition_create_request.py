# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .custom_property_entity_type import (
        CustomPropertyEntityType,
        CustomPropertyEntityTypeLiteral,
    )
    from .custom_property_type import CustomPropertyType, CustomPropertyTypeLiteral
    from .property_config import PropertyConfig, PropertyConfigParam


@dataclasses.dataclass(kw_only=True)
class CustomPropertyDefinitionCreateRequest(BaseModel):
    """The `CustomPropertyDefinitionCreateRequest` object."""

    entity_type: CustomPropertyEntityType | CustomPropertyEntityTypeLiteral

    key: str
    """Immutable machine name; letters, digits and underscores only. Unique per entity type."""

    name: str

    property_type: CustomPropertyType | CustomPropertyTypeLiteral

    config: PropertyConfig | PropertyConfigParam | None = None

    default_value: t.Any = None

    description: str | None | Unset = UNSET

    display_order: int | None = None

    required: bool | None = None


class _CustomPropertyDefinitionCreateRequestParamRequired(t.TypedDict):
    entity_type: CustomPropertyEntityType | CustomPropertyEntityTypeLiteral

    key: str
    """Immutable machine name; letters, digits and underscores only. Unique per entity type."""

    name: str

    property_type: CustomPropertyType | CustomPropertyTypeLiteral


class CustomPropertyDefinitionCreateRequestParam(
    _CustomPropertyDefinitionCreateRequestParamRequired, total=False
):
    """The JSON of :class:`CustomPropertyDefinitionCreateRequest` as a dict, keyed by its JSON names: methods take either."""

    config: PropertyConfig | PropertyConfigParam

    default_value: t.Any

    description: str | None

    display_order: int

    required: bool
