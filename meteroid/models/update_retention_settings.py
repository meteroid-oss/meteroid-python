# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class UpdateRetentionSettings(BaseModel):
    """A merge patch of the settings: a field left out is unchanged."""

    enabled: bool | None | Unset = UNSET
    """Turning the flow on needs it in your plan; turning it off never does."""

    offer_cooldown_days: int | None | Unset = UNSET
    """0 to 3650."""


class UpdateRetentionSettingsParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateRetentionSettings` as a dict, keyed by its JSON names: methods take either."""

    enabled: bool | None
    """Turning the flow on needs it in your plan; turning it off never does."""

    offer_cooldown_days: int | None
    """0 to 3650."""
