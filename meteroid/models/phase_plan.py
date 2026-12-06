# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class PhasePlan(BaseModel):
    """The plan a phase switches to, priced from the phase's start."""

    plan: str
    """By its id or its code."""

    option: str | None = None
    """By alias; none: the subscription's alias when the version has it, else the default."""

    version: int | None = None
    """The published version; none: the active one."""


class _PhasePlanParamRequired(t.TypedDict):
    plan: str
    """By its id or its code."""


class PhasePlanParam(_PhasePlanParamRequired, total=False):
    """The JSON of :class:`PhasePlan` as a dict, keyed by its JSON names: methods take either."""

    option: str
    """By alias; none: the subscription's alias when the version has it, else the default."""

    version: int
    """The published version; none: the active one."""
