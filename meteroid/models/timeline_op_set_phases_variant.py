# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .phase_input import PhaseInput, PhaseInputParam


@dataclasses.dataclass(kw_only=True)
class TimelineOpSetPhasesVariant(BaseModel):
    """The phases starting after today, replaced: those unchanged are kept."""

    phases: t.Sequence[PhaseInput | PhaseInputParam]

    type: t.Literal["set_phases"] = "set_phases"


class TimelineOpSetPhasesVariantParam(t.TypedDict):
    """The JSON of :class:`TimelineOpSetPhasesVariant` as a dict, keyed by its JSON names: methods take either."""

    phases: t.Sequence[PhaseInput | PhaseInputParam]

    type: t.Literal["set_phases"]
