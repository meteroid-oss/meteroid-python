# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ReorderRetentionReasons(BaseModel):
    """Every live reason, in the order the flow asks them."""

    ids: list[str]
    """The ids of all the live reasons, each once."""


class ReorderRetentionReasonsParam(t.TypedDict):
    """The JSON of :class:`ReorderRetentionReasons` as a dict, keyed by its JSON names: methods take either."""

    ids: list[str]
    """The ids of all the live reasons, each once."""
