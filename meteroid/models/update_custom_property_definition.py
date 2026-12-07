# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .custom_property_config import CustomPropertyConfig, CustomPropertyConfigParam


@dataclasses.dataclass(kw_only=True)
class UpdateCustomPropertyDefinition(BaseModel):
    """A merge patch: a field left out is unchanged, `null` clears it. The key, the entity type and
    the type are fixed."""

    config: CustomPropertyConfig | CustomPropertyConfigParam | None | Unset = UNSET
    """Replaces the config whole."""

    default_value: t.Any = None
    """The value a resource created without one gets; `null` removes it."""

    description: str | None | Unset = UNSET
    """What the property is for; `null` removes it."""

    display_order: int | None | Unset = UNSET
    """Where the dashboard shows it, lowest first."""

    name: str | None | Unset = UNSET
    """The property's name."""

    required: bool | None | Unset = UNSET
    """A resource of its type is refused without a value."""


class UpdateCustomPropertyDefinitionParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateCustomPropertyDefinition` as a dict, keyed by its JSON names: methods take either."""

    config: CustomPropertyConfig | CustomPropertyConfigParam | None
    """Replaces the config whole."""

    default_value: t.Any
    """The value a resource created without one gets; `null` removes it."""

    description: str | None
    """What the property is for; `null` removes it."""

    display_order: int | None
    """Where the dashboard shows it, lowest first."""

    name: str | None
    """The property's name."""

    required: bool | None
    """A resource of its type is refused without a value."""
