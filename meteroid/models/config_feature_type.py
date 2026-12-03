# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .config_value_type import ConfigValueType, ConfigValueTypeLiteral


@dataclasses.dataclass(kw_only=True)
class ConfigFeatureType(BaseModel):
    """A static, typed configuration value. No metric — resolved synchronously."""

    type: t.Literal["CONFIG"] = "CONFIG"

    value_type: ConfigValueType
    """The feature's value type, fixed at creation."""

    options: list[str] | None = None
    """Allowed values when `value_type = SELECT`. Empty otherwise."""


class _ConfigFeatureTypeParamRequired(t.TypedDict):
    type: t.Literal["CONFIG"]

    value_type: ConfigValueType | ConfigValueTypeLiteral
    """The feature's value type, fixed at creation."""


class ConfigFeatureTypeParam(_ConfigFeatureTypeParamRequired, total=False):
    """The JSON of :class:`ConfigFeatureType` as a dict, keyed by its JSON names: methods take either."""

    options: list[str]
    """Allowed values when `value_type = SELECT`. Empty otherwise."""
