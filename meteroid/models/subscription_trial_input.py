# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .custom_trial import CustomTrial, CustomTrialParam
from .no_trial import NoTrial, NoTrialParam

SubscriptionTrialInput: t.TypeAlias = t.Annotated[
    NoTrial | CustomTrial | UnknownVariant,
    Discriminator(
        "type",
        {
            "none": NoTrial,
            "custom": CustomTrial,
        },
    ),
]
"""The trial a new subscription starts with in place of the chosen offer's: none, or one of its
own terms. The offer's grants are given either way. A trial is free.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

SubscriptionTrialInputParam: t.TypeAlias = NoTrialParam | CustomTrialParam
"""The JSON of a :data:`SubscriptionTrialInput` variant as a dict, its `type` naming it: methods take either."""
