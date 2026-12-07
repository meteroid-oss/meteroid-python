# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .create_phase import CreatePhase, CreatePhaseParam


@dataclasses.dataclass(kw_only=True)
class PlanPhasesInput(BaseModel):
    """A draft's phase template, replaced whole: `[]` removes it."""

    phases: t.Sequence[CreatePhase | CreatePhaseParam]
    """In any order; each `offset_months` once."""


class PlanPhasesInputParam(t.TypedDict):
    """The JSON of :class:`PlanPhasesInput` as a dict, keyed by its JSON names: methods take either."""

    phases: t.Sequence[CreatePhase | CreatePhaseParam]
    """In any order; each `offset_months` once."""
