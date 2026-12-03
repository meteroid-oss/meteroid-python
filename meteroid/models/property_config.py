# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .select_option import SelectOption, SelectOptionParam


@dataclasses.dataclass(kw_only=True)
class PropertyConfig(BaseModel):
    """Type-specific configuration. Only the fields relevant to `property_type` are interpreted."""

    max: float | None = None

    max_length: int | None = None
    """Maximum length for `TEXT`."""

    min: float | None = None
    """Inclusive numeric bounds for `NUMBER`."""

    options: list[SelectOption] | None = None
    """Allowed choices for `SINGLE_SELECT` / `MULTI_SELECT`."""


class PropertyConfigParam(t.TypedDict, total=False):
    """The JSON of :class:`PropertyConfig` as a dict, keyed by its JSON names: methods take either."""

    max: float | None

    max_length: int | None
    """Maximum length for `TEXT`."""

    min: float | None
    """Inclusive numeric bounds for `NUMBER`."""

    options: t.Sequence[SelectOption | SelectOptionParam] | None
    """Allowed choices for `SINGLE_SELECT` / `MULTI_SELECT`."""
