# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .trial_awaits_decision import TrialAwaitsDecision
from .trial_cancels import TrialCancels
from .trial_converts import TrialConverts
from .trial_switches import TrialSwitches

TrialAtEnd: t.TypeAlias = t.Annotated[
    TrialConverts | TrialAwaitsDecision | TrialCancels | TrialSwitches | UnknownVariant,
    Discriminator(
        "type",
        {
            "convert": TrialConverts,
            "decide": TrialAwaitsDecision,
            "cancel": TrialCancels,
            "switch": TrialSwitches,
        },
    ),
]
"""What a trial's end does: `convert` billing starts; `decide` nothing is billed until the trial
is ended, extended or cancelled; `cancel` the subscription ends; `switch` it moves to a plan.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""
