# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class TrialAwaitsDecision(BaseModel):
    """Nothing is billed at the trial's end: its access goes on until the trial is ended
    (`…/trial/end`), extended or the subscription cancelled."""

    type: t.Literal["decide"] = "decide"
    """`decide`: names this variant of `QuoteTrialAtEnd`."""


class TrialAwaitsDecisionParam(t.TypedDict):
    """The JSON of :class:`TrialAwaitsDecision` as a dict, keyed by its JSON names: methods take either."""

    type: t.Literal["decide"]
    """`decide`: names this variant of `QuoteTrialAtEnd`."""
