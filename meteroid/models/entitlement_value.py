# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .boolean_entitlement_value import (
    BooleanEntitlementValue,
    BooleanEntitlementValueParam,
)
from .config_entitlement_value import (
    ConfigEntitlementValue,
    ConfigEntitlementValueParam,
)
from .metered_entitlement_value import (
    MeteredEntitlementValue,
    MeteredEntitlementValueParam,
)

EntitlementValue: t.TypeAlias = t.Annotated[
    BooleanEntitlementValue
    | MeteredEntitlementValue
    | ConfigEntitlementValue
    | UnknownVariant,
    Discriminator(
        "type",
        {
            "BOOLEAN": BooleanEntitlementValue,
            "METERED": MeteredEntitlementValue,
            "CONFIG": ConfigEntitlementValue,
        },
    ),
]
"""Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

EntitlementValueParam: t.TypeAlias = (
    BooleanEntitlementValueParam
    | MeteredEntitlementValueParam
    | ConfigEntitlementValueParam
)
"""The JSON of a :data:`EntitlementValue` variant as a dict, its `type` naming it: methods take either."""
