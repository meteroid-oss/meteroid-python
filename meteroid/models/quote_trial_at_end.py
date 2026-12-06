# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .trial_awaits_decision import TrialAwaitsDecision, TrialAwaitsDecisionParam
from .trial_converts import TrialConverts, TrialConvertsParam

QuoteTrialAtEnd: t.TypeAlias = t.Annotated[
    TrialConverts | TrialAwaitsDecision | UnknownVariant,
    Discriminator(
        "type",
        {
            "convert": TrialConverts,
            "decide": TrialAwaitsDecision,
        },
    ),
]
"""What the quoted trial's end does: `convert`, billing starts; `decide`, nothing is billed
until the trial is ended, extended or the subscription cancelled.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

QuoteTrialAtEndParam: t.TypeAlias = TrialConvertsParam | TrialAwaitsDecisionParam
"""The JSON of a :data:`QuoteTrialAtEnd` variant as a dict, its `type` naming it: methods take either."""
