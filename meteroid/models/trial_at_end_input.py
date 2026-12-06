# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .trial_awaits_decision import TrialAwaitsDecision, TrialAwaitsDecisionParam
from .trial_cancels import TrialCancels, TrialCancelsParam
from .trial_converts import TrialConverts, TrialConvertsParam
from .trial_switches_input import TrialSwitchesInput, TrialSwitchesInputParam

TrialAtEndInput: t.TypeAlias = t.Annotated[
    TrialConverts
    | TrialAwaitsDecision
    | TrialCancels
    | TrialSwitchesInput
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "convert": TrialConverts,
            "decide": TrialAwaitsDecision,
            "cancel": TrialCancels,
            "switch": TrialSwitchesInput,
        },
    ),
]
"""What a trial's end does, as written: `switch` names its plan.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

TrialAtEndInputParam: t.TypeAlias = (
    TrialConvertsParam
    | TrialAwaitsDecisionParam
    | TrialCancelsParam
    | TrialSwitchesInputParam
)
"""The JSON of a :data:`TrialAtEndInput` variant as a dict, its `type` naming it: methods take either."""
