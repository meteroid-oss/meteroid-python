# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .custom_property_config import CustomPropertyConfig, CustomPropertyConfigParam
    from .custom_property_entity import (
        CustomPropertyEntity,
        CustomPropertyEntityLiteral,
    )
    from .custom_property_type import CustomPropertyType, CustomPropertyTypeLiteral


@dataclasses.dataclass(kw_only=True)
class CreateCustomPropertyDefinition(BaseModel):
    """A custom property to define."""

    entity_type: CustomPropertyEntity | CustomPropertyEntityLiteral | str
    """The resource it applies to; immutable."""

    key: str
    """Letters, digits and `_`, at most 128; immutable."""

    name: str
    """The property's name, as the dashboard shows it."""

    type: CustomPropertyType | CustomPropertyTypeLiteral | str
    """What its value is; immutable."""

    config: CustomPropertyConfig | CustomPropertyConfigParam | None = None
    """What a value is checked against, beside its type; only the fields of the type are read."""

    default_value: t.Any = None
    """The value a resource created without one gets, of the property's type."""

    description: str | None | Unset = UNSET
    """What the property is for."""

    display_order: int | None = None
    """Where the dashboard shows it, lowest first; 0 by default."""

    required: bool | None = None
    """A resource of its type is refused without a value; `false` by default."""


class _CreateCustomPropertyDefinitionParamRequired(t.TypedDict):
    entity_type: CustomPropertyEntity | CustomPropertyEntityLiteral | str
    """The resource it applies to; immutable."""

    key: str
    """Letters, digits and `_`, at most 128; immutable."""

    name: str
    """The property's name, as the dashboard shows it."""

    type: CustomPropertyType | CustomPropertyTypeLiteral | str
    """What its value is; immutable."""


class CreateCustomPropertyDefinitionParam(
    _CreateCustomPropertyDefinitionParamRequired, total=False
):
    """The JSON of :class:`CreateCustomPropertyDefinition` as a dict, keyed by its JSON names: methods take either."""

    config: CustomPropertyConfig | CustomPropertyConfigParam
    """What a value is checked against, beside its type; only the fields of the type are read."""

    default_value: t.Any
    """The value a resource created without one gets, of the property's type."""

    description: str | None
    """What the property is for."""

    display_order: int
    """Where the dashboard shows it, lowest first; 0 by default."""

    required: bool
    """A resource of its type is refused without a value; `false` by default."""
