# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .custom_minimum import CustomMinimum, CustomMinimumParam
from .minimum_of_the_plan import MinimumOfThePlan, MinimumOfThePlanParam
from .no_minimum import NoMinimum, NoMinimumParam

SubscriptionMinimumInput: t.TypeAlias = t.Annotated[
    MinimumOfThePlan | NoMinimum | CustomMinimum | UnknownVariant,
    Discriminator(
        "type",
        {
            "plan": MinimumOfThePlan,
            "none": NoMinimum,
            "custom": CustomMinimum,
        },
    ),
]
"""The floor on what a new subscription is billed each period: its plan's (`plan`), none
(`none`), or its own (`custom`, Enterprise).

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

SubscriptionMinimumInputParam: t.TypeAlias = (
    MinimumOfThePlanParam | NoMinimumParam | CustomMinimumParam
)
"""The JSON of a :data:`SubscriptionMinimumInput` variant as a dict, its `type` naming it: methods take either."""
