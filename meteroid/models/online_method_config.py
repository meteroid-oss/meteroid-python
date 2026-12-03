# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class OnlineMethodConfig(BaseModel):
    """The `OnlineMethodConfig` object."""

    enabled: bool


class OnlineMethodConfigParam(t.TypedDict):
    """The JSON of :class:`OnlineMethodConfig` as a dict, keyed by its JSON names: methods take either."""

    enabled: bool
