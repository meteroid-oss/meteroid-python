# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .config_value import ConfigValue, ConfigValueParam


@dataclasses.dataclass(kw_only=True)
class ConfigEntitlementValue(BaseModel):
    """The `ConfigEntitlementValue` object."""

    type: t.Literal["CONFIG"] = "CONFIG"

    value: ConfigValue


class ConfigEntitlementValueParam(t.TypedDict):
    """The JSON of :class:`ConfigEntitlementValue` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["CONFIG"]

    value: ConfigValue | ConfigValueParam
